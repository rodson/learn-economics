#!/usr/bin/env python3
"""Fetch latest public FRED macro series, render an SVG dashboard, and update markdown snapshots.

Zero third-party dependencies: uses only Python 3 standard library.
"""

from __future__ import annotations

import csv
import datetime as dt
import io
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
ASSETS_DIR = DOCS_DIR / "assets"
SVG_PATH = ASSETS_DIR / "macro-dashboard.svg"
JSON_PATH = ASSETS_DIR / "macro-latest.json"
SNAPSHOT_MD = DOCS_DIR / "宏观数据与周期快照.md"
README_MD = ROOT / "README.md"

FRED_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}"

SERIES = [
    "DFF",
    "DGS2",
    "DGS10",
    "DGS30",
    "DFII10",
    "WALCL",
    "WRESBAL",
    "WTREGEN",
    "RRPONTSYD",
    "BAMLH0A0HYM2",
]


def fetch_fred_series(series_id: str, lookback_days: int = 760) -> list[tuple[str, float]]:
    url = FRED_URL.format(series=series_id)
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "learn-economics-macro-bot/1.0 (+https://github.com/rodson/learn-economics)"},
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        text = resp.read().decode("utf-8", errors="replace")

    cutoff = (dt.date.today() - dt.timedelta(days=lookback_days)).isoformat()
    rows: list[tuple[str, float]] = []
    reader = csv.reader(io.StringIO(text))
    next(reader, None)  # header
    for row in reader:
        if len(row) < 2:
            continue
        date_str, val_str = row[0].strip(), row[1].strip()
        if not val_str or val_str == "." or date_str < cutoff:
            continue
        try:
            rows.append((date_str, float(val_str)))
        except ValueError:
            continue
    return rows


def to_trillions(val: float, default_unit: str = "millions") -> float:
    """Normalize FRED balance-sheet quantities to USD trillions."""
    if default_unit == "billions":
        return val / 1_000.0
    return val / 1_000_000.0


def downsample(points: list[tuple[str, float]], max_points: int = 90) -> list[tuple[str, float]]:
    if len(points) <= max_points:
        return points
    step = (len(points) - 1) / (max_points - 1)
    out = [points[round(i * step)] for i in range(max_points - 1)]
    out.append(points[-1])
    return out


def build_polyline(
    points: list[tuple[str, float]],
    x0: float,
    y0: float,
    w: float,
    h: float,
    ymin: float,
    ymax: float,
) -> str:
    if len(points) < 2:
        return ""
    span = max(ymax - ymin, 1e-6)
    coords = []
    n = len(points)
    for i, (_, val) in enumerate(points):
        x = x0 + (i / (n - 1)) * w
        y = y0 + h - ((val - ymin) / span) * h
        coords.append(f"{x:.1f},{y:.1f}")
    return " ".join(coords)


def render_svg(data: dict[str, list[tuple[str, float]]], updated_date: str) -> str:
    dgs10 = downsample(data["DGS10"], 85)
    dgs2 = downsample(data["DGS2"], 85)
    tips10 = downsample(data["DFII10"], 85)
    hy = downsample(data["BAMLH0A0HYM2"], 85)

    latest_10y = data["DGS10"][-1][1]
    latest_2y = data["DGS2"][-1][1]
    spread_bps = round((latest_10y - latest_2y) * 100)
    latest_tips = data["DFII10"][-1][1]
    latest_hy = data["BAMLH0A0HYM2"][-1][1]
    latest_dff = data["DFF"][-1][1]

    walcl_t = to_trillions(data["WALCL"][-1][1], "millions")
    tga_t = to_trillions(data["WTREGEN"][-1][1], "millions")
    rrp_t = to_trillions(data["RRPONTSYD"][-1][1], "billions")
    net_liq_t = walcl_t - tga_t - rrp_t

    def panel_svg(
        px: float,
        py: float,
        pw: float,
        ph: float,
        title: str,
        badge: str,
        badge_color: str,
        series_list: list[tuple[str, str, list[tuple[str, float]]]],
        ref_line: tuple[float, str] | None = None,
    ) -> str:
        all_vals = [v for _, _, pts in series_list for _, v in pts]
        if ref_line is not None:
            all_vals.append(ref_line[0])
        lo = min(all_vals)
        hi = max(all_vals)
        pad = max((hi - lo) * 0.14, 0.25)
        ymin, ymax = lo - pad, hi + pad

        cx0, cy0, cw, ch = px + 44, py + 58, pw - 62, ph - 92
        lines = [
            f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="#111827" stroke="#1f2937" stroke-width="1.2"/>',
            f'<text x="{px + 16}" y="{py + 28}" fill="#f3f4f6" font-size="13.5" font-weight="600">{title}</text>',
            f'<text x="{px + pw - 16}" y="{py + 28}" fill="{badge_color}" font-size="13" font-weight="700" text-anchor="end">{badge}</text>',
        ]

        # Horizontal gridlines (3 ticks)
        for frac in (0.0, 0.5, 1.0):
            gy = cy0 + ch * (1 - frac)
            gv = ymin + (ymax - ymin) * frac
            lines.append(
                f'<line x1="{cx0:.1f}" y1="{gy:.1f}" x2="{cx0 + cw:.1f}" y2="{gy:.1f}" stroke="#1f2937" stroke-dasharray="3,3"/>'
            )
            lines.append(
                f'<text x="{cx0 - 8:.1f}" y="{gy + 4:.1f}" fill="#9ca3af" font-size="10.5" text-anchor="end">{gv:.1f}%</text>'
            )

        if ref_line is not None:
            rv, rlabel = ref_line
            ry = cy0 + ch - ((rv - ymin) / max(ymax - ymin, 1e-6)) * ch
            lines.append(
                f'<line x1="{cx0:.1f}" y1="{ry:.1f}" x2="{cx0 + cw:.1f}" y2="{ry:.1f}" stroke="#ef4444" stroke-opacity="0.65" stroke-dasharray="5,4"/>'
            )
            lines.append(
                f'<text x="{cx0 + cw:.1f}" y="{ry - 5:.1f}" fill="#f87171" font-size="10" text-anchor="end">{rlabel}</text>'
            )

        # Polylines & legend
        legend_x = px + 16
        for name, color, pts in series_list:
            poly = build_polyline(pts, cx0, cy0, cw, ch, ymin, ymax)
            lines.append(
                f'<polyline fill="none" stroke="{color}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" points="{poly}"/>'
            )
            last_x = cx0 + cw
            last_y = cy0 + ch - ((pts[-1][1] - ymin) / max(ymax - ymin, 1e-6)) * ch
            lines.append(f'<circle cx="{last_x:.1f}" cy="{last_y:.1f}" r="3.5" fill="{color}"/>')
            lines.append(f'<circle cx="{legend_x + 4}" cy="{py + 44}" r="3.5" fill="{color}"/>')
            lines.append(f'<text x="{legend_x + 12}" y="{py + 48}" fill="#9ca3af" font-size="10.5">{name}</text>')
            legend_x += 92

        # X axis start/end dates
        first_d = series_list[0][2][0][0][:7]
        last_d = series_list[0][2][-1][0][:7]
        lines.append(f'<text x="{cx0:.1f}" y="{py + ph - 12}" fill="#6b7280" font-size="10">{first_d}</text>')
        lines.append(
            f'<text x="{cx0 + cw:.1f}" y="{py + ph - 12}" fill="#6b7280" font-size="10" text-anchor="end">{last_d}</text>'
        )
        return "\n  ".join(lines)

    spread_str = f"10Y-2Y: {'+' if spread_bps >= 0 else ''}{spread_bps}bp"
    spread_color = "#34d399" if spread_bps >= 0 else "#f87171"
    hy_color = "#f87171" if latest_hy >= 5.0 else ("#fbbf24" if latest_hy >= 4.0 else "#34d399")

    p1 = panel_svg(
        24,
        104,
        368,
        296,
        "美债收益率曲线（24M）",
        spread_str,
        spread_color,
        [("10Y 美债", "#34d399", dgs10), ("2Y 美债", "#60a5fa", dgs2)],
    )
    p2 = panel_svg(
        416,
        104,
        368,
        296,
        "10Y TIPS 实际利率（24M）",
        f"{latest_tips:.2f}%",
        "#fbbf24",
        [("10Y TIPS", "#fbbf24", tips10)],
    )
    p3 = panel_svg(
        808,
        104,
        368,
        296,
        "美国高收益债信用利差（24M）",
        f"{latest_hy:.2f}%",
        hy_color,
        [("HY Spread", "#c084fc", hy)],
        ref_line=(5.0, "5.0% 风险警戒线"),
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 426" width="1200" height="426" role="img" aria-label="Learn Economics Live Macro Dashboard">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0b1120"/>
      <stop offset="100%" stop-color="#0f172a"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="426" rx="16" fill="url(#bg)"/>
  <text x="28" y="42" fill="#f8fafc" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="21" font-weight="700">Learn Economics · 全球宏观与流动性实时温度计</text>
  <text x="28" y="68" fill="#94a3b8" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="13">FRED 公开数据每周自动同步 · 联邦基金利率 {latest_dff:.2f}% · 10Y {latest_10y:.2f}% · 净流动性代理 ${net_liq_t:.2f}T（总资产 ${walcl_t:.2f}T − TGA ${tga_t:.2f}T − ON RRP ${rrp_t:.2f}T）</text>
  <text x="1172" y="42" fill="#34d399" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="12.5" font-weight="600" text-anchor="end">AUTO-UPDATED · {updated_date}</text>
  <text x="1172" y="68" fill="#64748b" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="11.5" text-anchor="end">github.com/rodson/learn-economics</text>
  <g font-family="-apple-system,BlinkMacSystemFont,'Segoe UI','PingFang SC','Noto Sans CJK SC',sans-serif">
  {p1}
  {p2}
  {p3}
  </g>
</svg>
"""


def replace_block(path: Path, new_block: str) -> bool:
    text = path.read_text(encoding="utf-8")
    pattern = re.compile(r"<!-- AUTO-MACRO:START -->.*?<!-- AUTO-MACRO:END -->", re.S)
    replacement = f"<!-- AUTO-MACRO:START -->\n{new_block.strip()}\n<!-- AUTO-MACRO:END -->"
    if not pattern.search(text):
        raise RuntimeError(f"Marker <!-- AUTO-MACRO:START --> not found in {path}")
    updated = pattern.sub(replacement, text, count=1)
    if updated != text:
        path.write_text(updated, encoding="utf-8")
        return True
    return False


def format_snapshot_block(data: dict[str, list[tuple[str, float]]], updated_date: str, img_rel_path: str) -> str:
    dff_d, dff = data["DFF"][-1]
    d2_d, d2 = data["DGS2"][-1]
    d10_d, d10 = data["DGS10"][-1]
    d30_d, d30 = data["DGS30"][-1]
    tips_d, tips = data["DFII10"][-1]
    walcl_d, walcl = data["WALCL"][-1]
    res_d, res = data["WRESBAL"][-1]
    tga_d, tga = data["WTREGEN"][-1]
    rrp_d, rrp = data["RRPONTSYD"][-1]
    hy_d, hy = data["BAMLH0A0HYM2"][-1]

    spread_bps = round((d10 - d2) * 100)
    walcl_t = to_trillions(walcl, "millions")
    res_t = to_trillions(res, "millions")
    tga_t = to_trillions(tga, "millions")
    rrp_t = to_trillions(rrp, "billions")
    net_liq_t = walcl_t - tga_t - rrp_t

    curve_state = "正向倾斜（未倒挂）" if spread_bps >= 0 else "收益率曲线倒挂（衰退预警区间）"
    hy_state = (
        "宽松/风险偏好健康（< 4.0%）"
        if hy < 4.0
        else ("信用警惕区间（4.0%–5.0%）" if hy < 5.0 else "信用紧张/风险爆发区间（≥ 5.0%）")
    )

    return f"""![全球宏观与流动性实时温度计]({img_rel_path})

> **自动同步时间**：`{updated_date}`（数据源：FRED 圣路易斯联储公开 CSV 端点，由 GitHub Actions 每周自动刷新）

| 核心宏观指标（FRED 代码） | 最新读数 | 数据日期 | 周期信号解读 |
| :--- | :---: | :---: | :--- |
| **联邦基金有效利率** (`DFF`) | **{dff:.2f}%** | `{dff_d}` | 全球无风险资金价格总锚 |
| **美债收益率曲线** (`DGS2` / `DGS10` / `DGS30`) | **{d2:.2f}% / {d10:.2f}% / {d30:.2f}%** | `{d10_d}` | 10Y−2Y 利差 **`{'+' if spread_bps >= 0 else ''}{spread_bps} bp`**，{curve_state} |
| **10Y TIPS 实际利率** (`DFII10`) | **{tips:.2f}%** | `{tips_d}` | 成长股估值与黄金定价核心实际锚 |
| **美联储总资产 / 净流动性代理** (`WALCL`) | **${walcl_t:.2f}T / ${net_liq_t:.2f}T** | `{walcl_d}` | 准备金 `${res_t:.2f}T` · TGA `${tga_t:.2f}T` · ON RRP `${rrp_t:.2f}T` |
| **美国高收益债信用利差** (`BAMLH0A0HYM2`) | **{hy:.2f}%** | `{hy_d}` | {hy_state} |
"""


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    fetched: dict[str, list[tuple[str, float]]] = {}
    for sid in SERIES:
        rows = fetch_fred_series(sid)
        if not rows:
            raise RuntimeError(f"Empty data returned for FRED series {sid}")
        fetched[sid] = rows
        print(f"Fetched {sid:13s}: {len(rows):4d} obs, latest {rows[-1][0]} = {rows[-1][1]}")

    updated_date = dt.date.today().isoformat()
    svg = render_svg(fetched, updated_date)
    SVG_PATH.write_text(svg, encoding="utf-8")

    summary = {
        "updated_date": updated_date,
        "series": {k: {"date": v[-1][0], "value": v[-1][1]} for k, v in fetched.items()},
    }
    JSON_PATH.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    if SNAPSHOT_MD.exists():
        block_doc = format_snapshot_block(fetched, updated_date, "./assets/macro-dashboard.svg")
        replace_block(SNAPSHOT_MD, block_doc)
    if README_MD.exists():
        block_readme = format_snapshot_block(fetched, updated_date, "./docs/assets/macro-dashboard.svg")
        replace_block(README_MD, block_readme)

    print(f"Successfully updated {SVG_PATH}, {JSON_PATH}, snapshot and README.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Error updating macro snapshot: {exc}", file=sys.stderr)
        sys.exit(1)
