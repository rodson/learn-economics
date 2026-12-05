#!/usr/bin/env python3
"""Fetch latest public US (FRED) & China/A-Share/HK macro series, render a 2x2 dual-thermometer
SVG dashboard, and update markdown snapshots in README.md and docs/宏观数据与周期快照.md.

Zero third-party dependencies: uses only Python 3 standard library.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import json
import re
import sys
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
ASSETS_DIR = DOCS_DIR / "assets"
SVG_PATH = ASSETS_DIR / "macro-dashboard.svg"
JSON_PATH = ASSETS_DIR / "macro-latest.json"
SNAPSHOT_MD = DOCS_DIR / "宏观数据与周期快照.md"
README_MD = ROOT / "README.md"

FRED_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}"
UA = "learn-economics-macro-bot/2.0 (+https://github.com/rodson/learn-economics)"

FRED_SERIES = [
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
    "DEXCHUS",
]

FRED_OPTIONAL_SERIES: list[str] = []


def http_get_text(url: str, timeout: int = 20) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def fetch_fred_series(series_id: str, lookback_days: int = 760) -> list[tuple[str, float]]:
    text = http_get_text(FRED_URL.format(series=series_id), timeout=25)
    cutoff = (dt.date.today() - dt.timedelta(days=lookback_days)).isoformat()
    rows: list[tuple[str, float]] = []
    reader = csv.reader(io.StringIO(text))
    next(reader, None)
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


def fetch_china_10y_eastmoney() -> tuple[str, float] | None:
    """Fetch daily China 10Y government bond yield from Eastmoney RPTA_WEB_TREASURYYIELD."""
    url = (
        "https://datacenter-web.eastmoney.com/api/data/v1/get?"
        "reportName=RPTA_WEB_TREASURYYIELD&columns=SOLAR_DATE,EMM00166466,EMM00166462"
        "&pageNumber=1&pageSize=5&sortColumns=SOLAR_DATE&sortTypes=-1"
    )
    try:
        payload = json.loads(http_get_text(url, timeout=12))
        rows = payload.get("result", {}).get("data", [])
        for row in rows:
            val = row.get("EMM00166466")
            d = str(row.get("SOLAR_DATE", ""))[:10]
            if val is not None and d:
                return (d, round(float(val), 4))
    except Exception:
        return None
    return None


def fetch_csi300_valuation_danjuan() -> dict[str, Any] | None:
    """Fetch latest CSI 300 (SH000300) PE-TTM, percentile & dividend yield from Danjuan."""
    url = "https://danjuanfunds.com/djapi/index_eva/dj"
    try:
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
                "Referer": "https://danjuanfunds.com/",
            },
        )
        with urllib.request.urlopen(req, timeout=12) as resp:
            payload = json.loads(resp.read().decode("utf-8", errors="replace"))
        items = payload.get("data", {}).get("items", [])
        for item in items:
            if item.get("index_code") == "SH000300":
                pe = float(item.get("pe") or 0)
                if 5.0 <= pe <= 45.0:
                    ts_ms = item.get("ts")
                    d_str = (
                        dt.datetime.fromtimestamp(ts_ms / 1000, tz=dt.timezone.utc).date().isoformat()
                        if ts_ms
                        else dt.date.today().isoformat()
                    )
                    return {
                        "date": d_str,
                        "value": round(pe, 2),
                        "pe_percentile": round(float(item.get("pe_percentile") or 0) * 100, 1),
                        "dividend_yield": round(float(item.get("yeild") or 0) * 100, 2),
                        "source": "Danjuan",
                    }
    except Exception:
        return None
    return None


def fetch_ah_premium_eastmoney() -> tuple[str, float] | None:
    """Try fetching Hang Seng Stock Connect China AH Premium Index (HSAHP)."""
    url = "https://push2.eastmoney.com/api/qt/stock/get?secid=100.HSAHP&fields=f43,f57,f58"
    try:
        payload = json.loads(http_get_text(url, timeout=10))
        data = payload.get("data") or {}
        raw = data.get("f43")
        if isinstance(raw, (int, float)) and raw > 0:
            val = raw / 100.0 if raw > 500 else float(raw)
            if 80.0 <= val <= 220.0:
                return (dt.date.today().isoformat(), round(val, 2))
    except Exception:
        return None
    return None


def to_trillions(val: float, default_unit: str = "millions") -> float:
    if default_unit == "billions":
        return val / 1_000.0
    return val / 1_000_000.0


def downsample(points: list[tuple[str, float]], max_points: int = 85) -> list[tuple[str, float]]:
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


def classify_erp(erp: float | None) -> tuple[str, str]:
    if erp is None:
        return ("暂缺实时 PE（关注官方估值）", "#94a3b8")
    if erp >= 6.0:
        return ("深度冰点 / 高赔率左侧区间（建议权益偏上限）", "#34d399")
    if erp >= 4.5:
        return ("偏低估 / 赔率友好区间（建议中性偏高配置）", "#34d399")
    if erp >= 3.0:
        return ("中性震荡区间（重结构与中观景气）", "#fbbf24")
    return ("权益偏贵 / 风险补偿偏薄（建议严控仓位与杠杆）", "#f87171")


def render_svg(
    data: dict[str, list[tuple[str, float]]],
    china: dict[str, Any],
    updated_date: str,
) -> str:
    dgs10 = downsample(data["DGS10"], 85)
    dgs2 = downsample(data["DGS2"], 85)
    tips10 = downsample(data["DFII10"], 85)
    hy = downsample(data["BAMLH0A0HYM2"], 85)
    usdcny_pts = downsample(data.get("DEXCHUS", []), 85)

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

    cn10y = china.get("cn10y", {}).get("value")
    csi300_pe = china.get("csi300_pe", {}).get("value")
    ah_idx = china.get("ah_premium", {}).get("value")
    usdcny = china.get("usdcny", {}).get("value")
    erp = round((100.0 / csi300_pe) - cn10y, 2) if (cn10y is not None and csi300_pe) else None
    cn_us_bps = round((cn10y - latest_10y) * 100) if cn10y is not None else None

    def panel_svg(
        px: float,
        py: float,
        pw: float,
        ph: float,
        title: str,
        badge: str,
        badge_color: str,
        series_list: list[tuple[str, str, list[tuple[str, float]]]],
        unit_suffix: str = "%",
        ref_line: tuple[float, str] | None = None,
    ) -> str:
        all_vals = [v for _, _, pts in series_list for _, v in pts]
        if ref_line is not None:
            all_vals.append(ref_line[0])
        lo = min(all_vals)
        hi = max(all_vals)
        pad = max((hi - lo) * 0.14, 0.12)
        ymin, ymax = lo - pad, hi + pad

        cx0, cy0, cw, ch = px + 48, py + 58, pw - 68, ph - 92
        lines = [
            f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="#111827" stroke="#1f2937" stroke-width="1.2"/>',
            f'<text x="{px + 18}" y="{py + 28}" fill="#f3f4f6" font-size="14" font-weight="600">{title}</text>',
            f'<text x="{px + pw - 18}" y="{py + 28}" fill="{badge_color}" font-size="13.5" font-weight="700" text-anchor="end">{badge}</text>',
        ]

        for frac in (0.0, 0.5, 1.0):
            gy = cy0 + ch * (1 - frac)
            gv = ymin + (ymax - ymin) * frac
            gv_str = f"{gv:.2f}" if unit_suffix == "" else f"{gv:.1f}"
            lines.append(
                f'<line x1="{cx0:.1f}" y1="{gy:.1f}" x2="{cx0 + cw:.1f}" y2="{gy:.1f}" stroke="#1f2937" stroke-dasharray="3,3"/>'
            )
            lines.append(
                f'<text x="{cx0 - 8:.1f}" y="{gy + 4:.1f}" fill="#9ca3af" font-size="10.5" text-anchor="end">{gv_str}{unit_suffix}</text>'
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

        legend_x = px + 18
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
            legend_x += 108

        first_d = series_list[0][2][0][0][:7]
        last_d = series_list[0][2][-1][0][:7]
        lines.append(f'<text x="{cx0:.1f}" y="{py + ph - 12}" fill="#6b7280" font-size="10">{first_d}</text>')
        lines.append(
            f'<text x="{cx0 + cw:.1f}" y="{py + ph - 12}" fill="#6b7280" font-size="10" text-anchor="end">{last_d}</text>'
        )
        return "\n  ".join(lines)

    def china_panel_svg(px: float, py: float, pw: float, ph: float) -> str:
        erp_label, erp_color = classify_erp(erp)
        badge = f"ERP {erp:.2f}%" if erp is not None else (f"USD/CNY {usdcny:.2f}" if usdcny else "CN MACRO")
        lines = [
            f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="#111827" stroke="#1f2937" stroke-width="1.2"/>',
            f'<text x="{px + 18}" y="{py + 28}" fill="#f3f4f6" font-size="14" font-weight="600">中国宏观与 A/H 赔率温度计</text>',
            f'<text x="{px + pw - 18}" y="{py + 28}" fill="{erp_color}" font-size="13.5" font-weight="700" text-anchor="end">{badge}</text>',
        ]

        # 4 KPI boxes inside the upper section of panel 4
        cards = [
            ("10Y 中债收益率", f"{cn10y:.2f}%" if cn10y is not None else "N/A", "#38bdf8"),
            ("中美 10Y 利差", f"{cn_us_bps:+d} bp" if cn_us_bps is not None else "N/A", "#f87171" if (cn_us_bps or 0) < -150 else "#fbbf24"),
            ("沪深 300 股债 ERP", f"{erp:.2f}%" if erp is not None else "N/A", erp_color),
            ("恒生 AH 溢价指数", f"{ah_idx:.1f}" if ah_idx is not None else "N/A", "#34d399" if (ah_idx or 0) >= 135 else "#cbd5e1"),
        ]
        cw_card = (pw - 52) / 2
        ch_card = 56
        for idx, (k, v, col) in enumerate(cards):
            c_col = idx % 2
            c_row = idx // 2
            cx = px + 18 + c_col * (cw_card + 16)
            cy = py + 44 + c_row * (ch_card + 10)
            lines.append(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{cw_card:.1f}" height="{ch_card}" rx="8" fill="#0f172a" stroke="#1e293b"/>')
            lines.append(f'<text x="{cx + 12:.1f}" y="{cy + 20:.1f}" fill="#94a3b8" font-size="10.5">{k}</text>')
            lines.append(f'<text x="{cx + 12:.1f}" y="{cy + 44:.1f}" fill="{col}" font-size="16.5" font-weight="700">{v}</text>')

        # Lower sparkline for USD/CNY if available, otherwise clean guidance bar
        if len(usdcny_pts) >= 2:
            sx0, sy0, sw, sh = px + 54, py + 184, pw - 74, 48
            vals = [v for _, v in usdcny_pts]
            lo, hi = min(vals), max(vals)
            pad = max((hi - lo) * 0.15, 0.05)
            ymin, ymax = lo - pad, hi + pad
            poly = build_polyline(usdcny_pts, sx0, sy0, sw, sh, ymin, ymax)
            lines.append(f'<text x="{px + 18}" y="{py + 177}" fill="#9ca3af" font-size="10.5">USD/CNY 汇率（24M · 最新 {usdcny_pts[-1][1]:.2f}）</text>')
            lines.append(f'<line x1="{sx0:.1f}" y1="{sy0 + sh:.1f}" x2="{sx0 + sw:.1f}" y2="{sy0 + sh:.1f}" stroke="#1f2937" stroke-dasharray="3,3"/>')
            lines.append(f'<text x="{sx0 - 6:.1f}" y="{sy0 + 8:.1f}" fill="#64748b" font-size="9.5" text-anchor="end">{ymax:.2f}</text>')
            lines.append(f'<text x="{sx0 - 6:.1f}" y="{sy0 + sh:.1f}" fill="#64748b" font-size="9.5" text-anchor="end">{ymin:.2f}</text>')
            lines.append(f'<polyline fill="none" stroke="#38bdf8" stroke-width="2" stroke-linejoin="round" points="{poly}"/>')
            last_y = sy0 + sh - ((usdcny_pts[-1][1] - ymin) / max(ymax - ymin, 1e-6)) * sh
            lines.append(f'<circle cx="{sx0 + sw:.1f}" cy="{last_y:.1f}" r="3.2" fill="#38bdf8"/>')
        else:
            lines.append(f'<rect x="{px + 18}" y="{py + 174}" width="{pw - 36}" height="52" rx="8" fill="#0f172a" stroke="#1e293b"/>')
            lines.append(f'<text x="{px + 30}" y="{py + 196}" fill="#94a3b8" font-size="11">周期信号诊断</text>')
            lines.append(f'<text x="{px + 30}" y="{py + 216}" fill="{erp_color}" font-size="12" font-weight="600">{erp_label}</text>')

        lines.append(f'<text x="{px + 18}" y="{py + ph - 12}" fill="#6b7280" font-size="10">信号：{erp_label}</text>')
        return "\n  ".join(lines)

    spread_str = f"10Y-2Y: {'+' if spread_bps >= 0 else ''}{spread_bps}bp"
    spread_color = "#34d399" if spread_bps >= 0 else "#f87171"
    hy_color = "#f87171" if latest_hy >= 5.0 else ("#fbbf24" if latest_hy >= 4.0 else "#34d399")

    p1 = panel_svg(
        24,
        102,
        566,
        248,
        "美债收益率曲线（24M）",
        spread_str,
        spread_color,
        [("10Y 美债", "#34d399", dgs10), ("2Y 美债", "#60a5fa", dgs2)],
    )
    p2 = panel_svg(
        610,
        102,
        566,
        248,
        "10Y TIPS 实际利率（24M）",
        f"{latest_tips:.2f}%",
        "#fbbf24",
        [("10Y TIPS", "#fbbf24", tips10)],
    )
    p3 = panel_svg(
        24,
        368,
        566,
        248,
        "美国高收益债信用利差（24M）",
        f"{latest_hy:.2f}%",
        hy_color,
        [("HY Spread", "#c084fc", hy)],
        ref_line=(5.0, "5.0% 风险警戒线"),
    )
    p4 = china_panel_svg(610, 368, 566, 248)

    cn_subtitle = (
        f" · 10Y 中债 {cn10y:.2f}% · 沪深300 ERP {erp:.2f}%"
        if (cn10y is not None and erp is not None)
        else (f" · USD/CNY {usdcny:.2f}" if usdcny else "")
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 640" width="1200" height="640" role="img" aria-label="Learn Economics US-China Dual Macro Dashboard">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0b1120"/>
      <stop offset="100%" stop-color="#0f172a"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="640" rx="16" fill="url(#bg)"/>
  <text x="28" y="42" fill="#f8fafc" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="21" font-weight="700">Learn Economics · 中美宏观与股债性价比双温度计</text>
  <text x="28" y="68" fill="#94a3b8" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI','PingFang SC','Noto Sans CJK SC',sans-serif" font-size="12.8">美联邦利率 {latest_dff:.2f}% · 美债10Y {latest_10y:.2f}% · 净流动性代理 USD {net_liq_t:.2f}T{cn_subtitle}</text>
  <text x="1172" y="42" fill="#34d399" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="12.5" font-weight="600" text-anchor="end">AUTO-UPDATED · {updated_date}</text>
  <text x="1172" y="68" fill="#64748b" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="11.5" text-anchor="end">github.com/rodson/learn-economics</text>
  <g font-family="-apple-system,BlinkMacSystemFont,'Segoe UI','PingFang SC','Noto Sans CJK SC',sans-serif">
  {p1}
  {p2}
  {p3}
  {p4}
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


def format_snapshot_block(
    data: dict[str, list[tuple[str, float]]],
    china: dict[str, Any],
    updated_date: str,
    img_rel_path: str,
) -> str:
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

    cn_rows: list[str] = []
    cn10y_info = china.get("cn10y")
    pe_info = china.get("csi300_pe")
    ah_info = china.get("ah_premium")
    fx_info = china.get("usdcny")

    if cn10y_info and cn10y_info.get("value") is not None:
        c10 = float(cn10y_info["value"])
        c10_d = cn10y_info.get("date", updated_date)
        diff_bps = round((c10 - d10) * 100)
        cn_rows.append(
            f"| **10Y 中国国债收益率 / 中美利差** | **`{c10:.2f}%` / `{diff_bps:+d} bp`** | `{c10_d}` | 国内无风险利率锚与跨境汇率/外资约束 |"
        )
    if cn10y_info and pe_info and cn10y_info.get("value") is not None and pe_info.get("value"):
        c10 = float(cn10y_info["value"])
        pe = float(pe_info["value"])
        erp = (100.0 / pe) - c10
        erp_desc, _ = classify_erp(erp)
        pe_d = pe_info.get("date", updated_date)
        cn_rows.append(
            f"| **A 股股债性价比 ERP（沪深 300）** | **`{erp:.2f}%`（PE {pe:.1f}x）** | `{pe_d}` | {erp_desc} |"
        )
    if ah_info and ah_info.get("value") is not None:
        ah_val = float(ah_info["value"])
        ah_d = ah_info.get("date", updated_date)
        ah_note = (
            "H 股折价显著（扣 20% 红利税后仍具性价比）"
            if ah_val >= 135
            else ("处于历史中性折价带（按税后红利打平线 125 甄别）" if ah_val >= 125 else "A/H 溢价偏低，港股通红利税后优势收窄")
        )
        cn_rows.append(f"| **恒生 AH 溢价指数** (`HSAHP`) | **`{ah_val:.1f}`** | `{ah_d}` | {ah_note} |")
    if fx_info and fx_info.get("value") is not None:
        fx_val = float(fx_info["value"])
        fx_d = fx_info.get("date", updated_date)
        cn_rows.append(
            f"| **美元兑人民币汇率** (`DEXCHUS`) | **`{fx_val:.4f}`** | `{fx_d}` | 港股外资流动性与跨境资产汇兑核心锚 |"
        )

    cn_section = "\n".join(cn_rows)
    if cn_section:
        cn_section = "\n" + cn_section

    # NOTE: All USD `$` figures are wrapped in backticks so VitePress MathJax and Pandoc
    # never misinterpret `$6.74T / $5.77T` as an inline LaTeX math block.
    return f"""![中美宏观与股债性价比双温度计]({img_rel_path})

> **自动同步时间**：`{updated_date}`（数据源：FRED 圣路易斯联储 + 公开中债/沪深300/AH溢价接口，由 GitHub Actions 每周自动刷新）

| 核心宏观与估值指标 | 最新读数 | 数据日期 | 周期信号解读 |
| :--- | :---: | :---: | :--- |
| **联邦基金有效利率** (`DFF`) | **`{dff:.2f}%`** | `{dff_d}` | 全球无风险资金价格总锚 |
| **美债收益率曲线** (`DGS2` / `DGS10` / `DGS30`) | **`{d2:.2f}%` / `{d10:.2f}%` / `{d30:.2f}%`** | `{d10_d}` | 10Y−2Y 利差 **`{'+' if spread_bps >= 0 else ''}{spread_bps} bp`**，{curve_state} |
| **10Y TIPS 实际利率** (`DFII10`) | **`{tips:.2f}%`** | `{tips_d}` | 成长股估值与黄金定价核心实际锚 |
| **美联储总资产 / 净流动性代理** (`WALCL`) | **`${walcl_t:.2f}T` / `${net_liq_t:.2f}T`** | `{walcl_d}` | 准备金 `${res_t:.2f}T` · TGA `${tga_t:.2f}T` · ON RRP `${rrp_t:.2f}T` |
| **美国高收益债信用利差** (`BAMLH0A0HYM2`) | **`{hy:.2f}%`** | `{hy_d}` | {hy_state} |{cn_section}
"""


def load_cached_json() -> dict[str, Any]:
    if JSON_PATH.exists():
        try:
            return json.loads(JSON_PATH.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def main() -> None:
    parser = argparse.ArgumentParser(description="Update US+China macro dashboard and snapshots.")
    parser.add_argument(
        "--from-cache",
        action="store_true",
        help="Re-render markdown & SVG using cached docs/assets/macro-latest.json without network calls.",
    )
    args = parser.parse_args()

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    cached = load_cached_json()

    if args.from_cache:
        if not cached or "series" not in cached:
            raise RuntimeError("No cached macro-latest.json found for --from-cache mode.")
        updated_date = cached.get("updated_date", dt.date.today().isoformat())
        series_map = cached["series"]
        fetched: dict[str, list[tuple[str, float]]] = {}
        for sid, info in series_map.items():
            history = cached.get("history", {}).get(sid)
            if history:
                fetched[sid] = [(d, float(v)) for d, v in history]
            else:
                fetched[sid] = [(info["date"], float(info["value"])), (info["date"], float(info["value"]))]
        china = cached.get("china", {})
    else:
        fetched = {}
        for sid in FRED_SERIES:
            rows = fetch_fred_series(sid)
            if not rows:
                raise RuntimeError(f"Empty data returned for FRED series {sid}")
            fetched[sid] = rows
            print(f"Fetched FRED {sid:13s}: {len(rows):4d} obs, latest {rows[-1][0]} = {rows[-1][1]}")

        optional_fred: dict[str, list[tuple[str, float]]] = {}
        for sid in FRED_OPTIONAL_SERIES:
            try:
                rows = fetch_fred_series(sid, lookback_days=1100)
                if rows:
                    optional_fred[sid] = rows
                    print(f"Fetched FRED {sid:13s}: {len(rows):4d} obs, latest {rows[-1][0]} = {rows[-1][1]}")
            except Exception as exc:
                print(f"Optional FRED {sid} skipped: {exc}", file=sys.stderr)

        cached_china = cached.get("china", {})
        china = {}

        # China 10Y yield: Eastmoney daily -> FRED monthly -> cached
        cn10y_live = fetch_china_10y_eastmoney()
        if cn10y_live:
            china["cn10y"] = {"date": cn10y_live[0], "value": cn10y_live[1], "source": "Eastmoney"}
        elif "IRLTLT01CNM156N" in optional_fred:
            d, v = optional_fred["IRLTLT01CNM156N"][-1]
            china["cn10y"] = {"date": d, "value": v, "source": "FRED"}
        elif "cn10y" in cached_china:
            china["cn10y"] = cached_china["cn10y"]

        # CSI 300 PE-TTM & valuation: Danjuan -> cached
        pe_live = fetch_csi300_valuation_danjuan()
        if pe_live:
            china["csi300_pe"] = pe_live
        elif "csi300_pe" in cached_china:
            china["csi300_pe"] = cached_china["csi300_pe"]

        # Hang Seng AH Premium: Eastmoney -> cached
        ah_live = fetch_ah_premium_eastmoney()
        if ah_live:
            china["ah_premium"] = {"date": ah_live[0], "value": ah_live[1], "source": "Eastmoney"}
        elif "ah_premium" in cached_china:
            china["ah_premium"] = cached_china["ah_premium"]

        # USD/CNY from FRED DEXCHUS
        if "DEXCHUS" in fetched and fetched["DEXCHUS"]:
            d, v = fetched["DEXCHUS"][-1]
            china["usdcny"] = {"date": d, "value": v, "source": "FRED"}
        elif "usdcny" in cached_china:
            china["usdcny"] = cached_china["usdcny"]

        updated_date = dt.date.today().isoformat()

        summary = {
            "updated_date": updated_date,
            "series": {k: {"date": v[-1][0], "value": v[-1][1]} for k, v in fetched.items()},
            "china": china,
            "history": {
                k: downsample(fetched[k], 85)
                for k in ("DGS10", "DGS2", "DFII10", "BAMLH0A0HYM2", "DEXCHUS")
                if k in fetched
            },
        }
        JSON_PATH.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Render SVG only when real multi-point history exists (or when live fetched)
    has_history = len(fetched.get("DGS10", [])) > 2
    if has_history or not SVG_PATH.exists():
        svg = render_svg(fetched, china, updated_date)
        SVG_PATH.write_text(svg, encoding="utf-8")

    if SNAPSHOT_MD.exists():
        block_doc = format_snapshot_block(fetched, china, updated_date, "./assets/macro-dashboard.svg")
        replace_block(SNAPSHOT_MD, block_doc)
    if README_MD.exists():
        block_readme = format_snapshot_block(fetched, china, updated_date, "./docs/assets/macro-dashboard.svg")
        replace_block(README_MD, block_readme)

    print(f"Successfully updated snapshots (updated_date={updated_date}, has_history={has_history}).")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Error updating macro snapshot: {exc}", file=sys.stderr)
        sys.exit(1)
