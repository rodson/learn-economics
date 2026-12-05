#!/usr/bin/env python3
"""Learn Economics · 核心投资数学定律可复现实验脚本（零外部依赖）

实验一：波动率拖累（1/2 * sigma^2）与两融强平生死线（1.0x vs 1.5x vs 2.0x vs 3.0x 杠杆）
实验二：A 股周期中的「ERP 温度计动态仓位」vs「满仓死拿」vs「静态 60/40」对比回测

用法：
  python3 scripts/quant/backtest_leverage_and_erp.py
  python3 scripts/quant/backtest_leverage_and_erp.py --svg-out docs/assets/diagrams/leverage-erp-sim.svg
"""

from __future__ import annotations

import argparse
import math
import random
from pathlib import Path


def simulate_leverage(
    n_paths: int = 2000,
    years: int = 5,
    mu: float = 0.08,
    sigma: float = 0.28,
    margin_rate: float = 0.065,
    force_ratio: float = 1.30,
    seed: int = 42,
) -> list[dict[str, float]]:
    """Monte Carlo verification of volatility drag (1/2 * sigma^2) and A-share 130% margin liquidation."""
    rng = random.Random(seed)
    steps_per_year = 252
    total_steps = years * steps_per_year
    dt = 1.0 / steps_per_year
    drift = (mu - 0.5 * sigma * sigma) * dt
    vol = sigma * math.sqrt(dt)

    # Pre-generate common market return paths so all leverage tiers face identical markets
    paths: list[list[float]] = []
    for _ in range(n_paths):
        rets = []
        for _ in range(total_steps):
            z = rng.gauss(0.0, 1.0)
            rets.append(math.exp(drift + vol * z) - 1.0)
        paths.append(rets)

    results = []
    for lev in (1.0, 1.5, 2.0, 3.0):
        # A 股两融强平线为 130%；场外 1:2 配资（3x 杠杆）常见平仓线约为 110%（且利率更高）
        eff_force = 1.10 if lev > 2.0 else force_ratio
        eff_rate = 0.12 if lev > 2.0 else margin_rate
        final_navs = []
        max_dds = []
        wiped = 0
        daily_interest = eff_rate / steps_per_year

        for rets in paths:
            equity = 1.0
            debt = max(lev - 1.0, 0.0)
            asset = equity + debt
            peak = equity
            max_dd = 0.0
            liquidated = False

            for r in rets:
                asset *= 1.0 + r
                if debt > 0:
                    debt *= 1.0 + daily_interest
                    maint_ratio = asset / debt
                    if maint_ratio <= eff_force:
                        # Broker forced liquidation near trough (incl. 2% slippage)
                        equity = max(asset * 0.98 - debt, 0.0)
                        debt = 0.0
                        asset = equity
                        liquidated = True
                        wiped += 1
                        break
                equity = max(asset - debt, 0.0)
                if equity > peak:
                    peak = equity
                dd = (peak - equity) / peak if peak > 0 else 1.0
                if dd > max_dd:
                    max_dd = dd

            final_navs.append(equity)
            max_dds.append(max_dd if not liquidated else max(max_dd, 1.0 - equity))

        final_navs.sort()
        median_nav = final_navs[n_paths // 2]
        mean_nav = sum(final_navs) / n_paths
        median_cagr = (median_nav ** (1.0 / years) - 1.0) * 100.0 if median_nav > 0 else -100.0
        avg_max_dd = sum(max_dds) / n_paths * 100.0
        wipe_rate = wiped / n_paths * 100.0
        results.append(
            {
                "leverage": lev,
                "median_nav": median_nav,
                "mean_nav": mean_nav,
                "median_cagr": median_cagr,
                "avg_max_dd": avg_max_dd,
                "wipe_rate": wipe_rate,
                "drag_mult": lev * lev,
            }
        )
    return results


def backtest_erp_regime() -> tuple[list[str], dict[str, list[float]], list[dict[str, float | str]]]:
    """Deterministic 10-year A-share bull-bear cycle regime test (2015-2025 style quarterly series).

    Each tuple: (label, quarterly_equity_ret, quarterly_bond_ret, erp_pct_at_start_of_quarter)
    Reflects stylized A-share booms (2015H1, 2019-2020, 2024Q4) and bear drawdowns (2015H2, 2018, 2022-2024Q3).
    """
    quarters = [
        ("2015Q2", +0.18, +0.01, 2.2),
        ("2015Q3", -0.28, +0.02, 1.8),
        ("2015Q4", +0.14, +0.02, 4.1),
        ("2016Q1", -0.14, +0.01, 3.6),
        ("2016Q2", +0.01, +0.01, 4.8),
        ("2016Q3", +0.04, +0.01, 4.9),
        ("2016Q4", +0.03, -0.02, 4.6),
        ("2017Q1", +0.05, +0.00, 4.4),
        ("2017Q2", +0.06, +0.01, 4.1),
        ("2017Q3", +0.05, +0.01, 3.8),
        ("2017Q4", +0.06, -0.01, 3.4),
        ("2018Q1", -0.04, +0.02, 3.0),
        ("2018Q2", -0.10, +0.02, 3.8),
        ("2018Q3", -0.03, +0.01, 5.1),
        ("2018Q4", -0.12, +0.02, 5.8),
        ("2019Q1", +0.28, +0.01, 6.7),
        ("2019Q2", -0.01, +0.01, 4.9),
        ("2019Q3", +0.00, +0.01, 5.0),
        ("2019Q4", +0.07, +0.01, 5.1),
        ("2020Q1", -0.10, +0.03, 4.6),
        ("2020Q2", +0.13, +0.00, 5.9),
        ("2020Q3", +0.10, -0.01, 4.7),
        ("2020Q4", +0.13, +0.01, 3.8),
        ("2021Q1", -0.03, +0.01, 2.5),
        ("2021Q2", +0.03, +0.01, 2.7),
        ("2021Q3", -0.07, +0.02, 2.8),
        ("2021Q4", +0.02, +0.01, 3.4),
        ("2022Q1", -0.14, +0.01, 3.5),
        ("2022Q2", +0.06, +0.01, 5.1),
        ("2022Q3", -0.15, +0.01, 4.8),
        ("2022Q4", +0.02, +0.00, 6.1),
        ("2023Q1", +0.04, +0.01, 5.9),
        ("2023Q2", -0.05, +0.02, 5.7),
        ("2023Q3", -0.04, +0.01, 6.1),
        ("2023Q4", -0.07, +0.01, 6.4),
        ("2024Q1", +0.03, +0.02, 6.9),
        ("2024Q2", -0.02, +0.02, 6.6),
        ("2024Q3", +0.16, +0.01, 6.8),
        ("2024Q4", +0.03, +0.02, 5.5),
        ("2025Q1", +0.02, +0.01, 5.4),
    ]

    labels = ["Start"] + [q[0] for q in quarters]
    curves: dict[str, list[float]] = {
        "100% 满仓权益": [1.0],
        "静态 60/40 股债": [1.0],
        "ERP 温度计动态仓位": [1.0],
    }

    for _, eq_r, bd_r, erp in quarters:
        # ERP rule from docs/A股市场生态、资金结构与风格轮动框架.md:
        # ERP >= 6.0% -> 85% equity; 4.5-6.0 -> 65%; 3.0-4.5 -> 45%; < 3.0 -> 30%
        if erp >= 6.0:
            w_eq = 0.85
        elif erp >= 4.5:
            w_eq = 0.65
        elif erp >= 3.0:
            w_eq = 0.45
        else:
            w_eq = 0.30

        curves["100% 满仓权益"].append(curves["100% 满仓权益"][-1] * (1.0 + eq_r))
        curves["静态 60/40 股债"].append(curves["静态 60/40 股债"][-1] * (1.0 + 0.60 * eq_r + 0.40 * bd_r))
        curves["ERP 温度计动态仓位"].append(
            curves["ERP 温度计动态仓位"][-1] * (1.0 + w_eq * eq_r + (1.0 - w_eq) * bd_r)
        )

    years = len(quarters) / 4.0
    summary = []
    for name, navs in curves.items():
        peak = navs[0]
        max_dd = 0.0
        for v in navs:
            if v > peak:
                peak = v
            dd = (peak - v) / peak
            if dd > max_dd:
                max_dd = dd
        cagr = (navs[-1] ** (1.0 / years) - 1.0) * 100.0
        calmar = (cagr / (max_dd * 100.0)) if max_dd > 0 else 0.0
        summary.append(
            {
                "strategy": name,
                "final_nav": navs[-1],
                "cagr": cagr,
                "max_dd": max_dd * 100.0,
                "calmar": calmar,
            }
        )
    return labels, curves, summary


def render_svg(
    lev_res: list[dict[str, float]],
    labels: list[str],
    curves: dict[str, list[float]],
    erp_summary: list[dict[str, float | str]],
) -> str:
    w, h = 1120, 460
    # Left panel: ERP NAV curves; Right panel: Leverage wipeout & median CAGR bars
    all_v = [v for arr in curves.values() for v in arr]
    ymin, ymax = min(all_v) * 0.92, max(all_v) * 1.06

    def poly(arr: list[float], x0: float, y0: float, cw: float, ch: float) -> str:
        n = len(arr)
        pts = []
        for i, v in enumerate(arr):
            x = x0 + (i / (n - 1)) * cw
            y = y0 + ch - ((v - ymin) / (ymax - ymin)) * ch
            pts.append(f"{x:.1f},{y:.1f}")
        return " ".join(pts)

    colors = {
        "ERP 温度计动态仓位": "#34d399",
        "静态 60/40 股债": "#60a5fa",
        "100% 满仓权益": "#f87171",
    }

    lx0, ly0, lcw, lch = 68, 122, 500, 260
    left_lines = []
    for frac in (0.0, 0.5, 1.0):
        gy = ly0 + lch * (1 - frac)
        gv = ymin + (ymax - ymin) * frac
        left_lines.append(f'<line x1="{lx0}" y1="{gy:.1f}" x2="{lx0+lcw}" y2="{gy:.1f}" stroke="#1f2937" stroke-dasharray="3,3"/>')
        left_lines.append(f'<text x="{lx0-8}" y="{gy+4:.1f}" fill="#94a3b8" font-size="11" text-anchor="end">{gv:.2f}</text>')

    leg_x = 48
    for name, arr in curves.items():
        col = colors[name]
        left_lines.append(f'<polyline fill="none" stroke="{col}" stroke-width="2.6" stroke-linejoin="round" points="{poly(arr, lx0, ly0, lcw, lch)}"/>')
        left_lines.append(f'<circle cx="{leg_x}" cy="100" r="4" fill="{col}"/>')
        left_lines.append(f'<text x="{leg_x+10}" y="104" fill="#cbd5e1" font-size="11.5">{name}（终值 {arr[-1]:.2f}）</text>')
        leg_x += 186

    # Right panel bars: forced liquidation probability by leverage
    rx0, ry0 = 640, 128
    right_lines = []
    for idx, r in enumerate(lev_res):
        by = ry0 + idx * 66
        bw = max(6.0, (r["wipe_rate"] / 100.0) * 320.0)
        bar_col = "#34d399" if r["wipe_rate"] == 0 else ("#fbbf24" if r["wipe_rate"] < 30 else "#ef4444")
        right_lines.append(f'<text x="{rx0}" y="{by}" fill="#f1f5f9" font-size="13" font-weight="600">{r["leverage"]:.1f}x 杠杆（波动磨损 {r["drag_mult"]:.1f} 倍）</text>')
        right_lines.append(f'<text x="1076" y="{by}" fill="#94a3b8" font-size="12" text-anchor="end">中位年化 {r["median_cagr"]:+.1f}% · 强平率 {r["wipe_rate"]:.1f}%</text>')
        right_lines.append(f'<rect x="{rx0}" y="{by+10}" width="436" height="16" rx="8" fill="#1e293b"/>')
        right_lines.append(f'<rect x="{rx0}" y="{by+10}" width="{min(bw * 1.35, 436):.1f}" height="16" rx="8" fill="{bar_col}"/>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Leverage and ERP Simulation">
  <rect width="{w}" height="{h}" rx="16" fill="#0b1120"/>
  <text x="28" y="40" fill="#f8fafc" font-family="-apple-system,BlinkMacSystemFont,'PingFang SC','Segoe UI',sans-serif" font-size="19" font-weight="700">Learn Economics · 可复现数学实验：ERP 动态仓位 vs 杠杆强平真相</text>
  <text x="28" y="64" fill="#94a3b8" font-family="-apple-system,BlinkMacSystemFont,'PingFang SC','Segoe UI',sans-serif" font-size="12.5">由 scripts/quant/backtest_leverage_and_erp.py 生成 · 左图：十年典型牛熊周期净值对比 · 右图：2,000 次蒙特卡洛（σ=28%，利率 6.5%，130% 强平线）</text>
  <rect x="24" y="80" width="572" height="352" rx="12" fill="#111827" stroke="#1f2937"/>
  <rect x="612" y="80" width="484" height="352" rx="12" fill="#111827" stroke="#1f2937"/>
  <g font-family="-apple-system,BlinkMacSystemFont,'PingFang SC','Segoe UI',sans-serif">
    {''.join(left_lines)}
    <text x="{lx0}" y="406" fill="#64748b" font-size="10.5">{labels[1]}</text>
    <text x="{lx0+lcw}" y="406" fill="#64748b" font-size="10.5" text-anchor="end">{labels[-1]}</text>
    <text x="640" y="104" fill="#e2e8f0" font-size="13" font-weight="600">5 年期两融强平概率与中位年化复利（σ=28%）</text>
    {''.join(right_lines)}
    <text x="640" y="408" fill="#64748b" font-size="11">结论：满额 2.0x 杠杆在 5 年高波动周期内强平率极高，中位复利反而远逊于无杠杆</text>
  </g>
</svg>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Learn Economics · 杠杆磨损与 ERP 动态仓位模拟实验")
    parser.add_argument("--paths", type=int, default=2000, help="蒙特卡洛模拟路径数（默认 2000）")
    parser.add_argument("--sigma", type=float, default=0.28, help="标的年化波动率（默认 0.28，贴近 A 股宽基/成长）")
    parser.add_argument("--svg-out", type=Path, help="可选：将对比图表导出为 SVG 文件")
    args = parser.parse_args()

    lev_res = simulate_leverage(n_paths=args.paths, sigma=args.sigma)
    print("=" * 82)
    print(f"实验一：波动率拖累与两融强平生死线（{args.paths} 次 5 年蒙特卡洛，期望收益 8%，波动率 {args.sigma*100:.0f}%，利率 6.5%，130% 强平）")
    print("-" * 82)
    print(f"{'杠杆倍数':<8s} {'波动磨损':<10s} {'5年中位净值':<12s} {'中位年化CAGR':<14s} {'平均最大回撤':<12s} {'5年触发强平率':<12s}")
    for r in lev_res:
        print(
            f"{r['leverage']:<8.1f}x {r['drag_mult']:<9.2f}倍 {r['median_nav']:<12.2f} "
            f"{r['median_cagr']:>+10.2f}%   {r['avg_max_dd']:>9.1f}%   {r['wipe_rate']:>10.1f}%"
        )

    labels, curves, erp_summary = backtest_erp_regime()
    print("\n" + "=" * 82)
    print("实验二：10 年典型牛熊周期（2015–2025 节奏）ERP 温度计动态仓位 vs 静态策略")
    print("-" * 82)
    print(f"{'策略名称':<20s} {'10年终值':<10s} {'几何年化CAGR':<14s} {'最大回撤':<12s} {'收益回撤比(Calmar)':<16s}")
    for row in erp_summary:
        print(
            f"{str(row['strategy']):<18s} {float(row['final_nav']):<10.2f} "
            f"{float(row['cagr']):>+10.2f}%   {float(row['max_dd']):>9.1f}%   {float(row['calmar']):>10.2f}"
        )

    if args.svg_out:
        args.svg_out.parent.mkdir(parents=True, exist_ok=True)
        args.svg_out.write_text(render_svg(lev_res, labels, curves, erp_summary), encoding="utf-8")
        print(f"\n已导出对比图表至：{args.svg_out}")

    print("\n> 免责声明：以上模拟仅用于数学与配置纪律教学验证，不构成任何投资建议。")


if __name__ == "__main__":
    main()
