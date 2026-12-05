#!/usr/bin/env python3
"""Learn Economics · A/H 股息率税后性价比与溢价打平线扫描器

精准核算港股通个人投资者 20%（H 股）/ 28%（部分红筹股）红利税后的真实到手股息率，
对比持股满 1 年免红利税的 A 股，按「税后股息差」从高到低排序。

用法：
  # 1. 零依赖离线运行教学样本
  python3 scripts/quant/ah_dividend_scanner.py --demo

  # 2. 联网拉取实时 A/H 价格扫描（需先 pip install akshare）
  python3 scripts/quant/ah_dividend_scanner.py --live

  # 3. 输出 Markdown 表格
  python3 scripts/quant/ah_dividend_scanner.py --demo --markdown
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass


@dataclass
class AHQuote:
    name: str
    a_code: str
    h_code: str
    a_price_cny: float
    h_price_hkd: float
    dps_cny: float  # 近一年每股分红（人民币元）
    hk_tax_pct: int  # 20 (H 股) 或 28 (部分红筹股)


# 经典 A/H 蓝筹教学参考快照（用于演示 20%/28% 红利税对真实性价比的改写）
DEMO_QUOTES = [
    AHQuote("中国海油", "600938", "00883", 28.50, 19.60, 1.25, 28),
    AHQuote("中国移动", "600941", "00941", 104.00, 74.50, 4.60, 28),
    AHQuote("工商银行", "601398", "01398", 6.10, 4.75, 0.31, 20),
    AHQuote("建设银行", "601939", "00939", 7.80, 6.05, 0.40, 20),
    AHQuote("中国石油", "601857", "00857", 8.60, 6.10, 0.44, 20),
    AHQuote("中国神华", "601088", "01088", 40.50, 33.80, 2.26, 20),
    AHQuote("招商银行", "600036", "03968", 38.20, 39.10, 1.97, 20),
    AHQuote("中国平安", "601318", "02318", 54.00, 47.20, 2.43, 20),
]


def fetch_live_quotes(fx_rate: float) -> list[AHQuote]:
    try:
        import akshare as ak  # type: ignore
    except ImportError:
        print("未安装 akshare。请先运行 `pip install akshare`，或使用 `--demo` 零依赖体验。", file=sys.stderr)
        sys.exit(2)

    df = ak.stock_zh_ah_spot_em()
    if df is None or df.empty:
        raise RuntimeError("未能获取到 A/H 实时比价列表")

    dps_lookup = {q.a_code: (q.dps_cny, q.hk_tax_pct) for q in DEMO_QUOTES}
    live: list[AHQuote] = []
    for _, row in df.iterrows():
        a_code = str(row.get("A股代码", "")).strip()
        if a_code not in dps_lookup:
            continue
        a_price = float(row.get("A股-最新价") or 0)
        h_price = float(row.get("H股-最新价") or 0)
        if a_price <= 0 or h_price <= 0:
            continue
        dps, tax = dps_lookup[a_code]
        live.append(
            AHQuote(
                name=str(row.get("名称", a_code)),
                a_code=a_code,
                h_code=str(row.get("H股代码", "")),
                a_price_cny=a_price,
                h_price_hkd=h_price,
                dps_cny=dps,
                hk_tax_pct=tax,
            )
        )
    return live or DEMO_QUOTES


def analyze(quotes: list[AHQuote], fx_rate: float) -> list[dict[str, float | str | int]]:
    rows = []
    for q in quotes:
        h_cny = q.h_price_hkd * fx_rate
        ah_premium = (q.a_price_cny / h_cny - 1.0) * 100.0
        a_yield = (q.dps_cny / q.a_price_cny) * 100.0
        h_gross = (q.dps_cny / h_cny) * 100.0
        h_net = h_gross * (1.0 - q.hk_tax_pct / 100.0)
        spread = h_net - a_yield
        breakeven = (1.0 / (1.0 - q.hk_tax_pct / 100.0) - 1.0) * 100.0
        verdict = "H股税后占优" if spread > 0.3 else ("接近打平" if spread >= -0.2 else "A股免税更划算")
        rows.append(
            {
                "name": q.name,
                "a_code": q.a_code,
                "h_code": q.h_code,
                "a_price": q.a_price_cny,
                "h_cny": h_cny,
                "ah_premium": ah_premium,
                "tax": q.hk_tax_pct,
                "breakeven": breakeven,
                "a_yield": a_yield,
                "h_gross": h_gross,
                "h_net": h_net,
                "spread": spread,
                "verdict": verdict,
            }
        )
    rows.sort(key=lambda r: float(r["spread"]), reverse=True)
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description="Learn Economics · A/H 税后股息性价比扫描器")
    parser.add_argument("--demo", action="store_true", help="使用内置主流 A/H 蓝筹参考快照（零依赖）")
    parser.add_argument("--live", action="store_true", help="通过 AkShare 拉取实时 A/H 价格")
    parser.add_argument("--fx", type=float, default=0.92, help="港元兑人民币参考汇率（默认 0.92）")
    parser.add_argument("--markdown", action="store_true", help="输出 Markdown 表格")
    args = parser.parse_args()

    quotes = fetch_live_quotes(args.fx) if args.live else DEMO_QUOTES
    rows = analyze(quotes, args.fx)

    if args.markdown:
        print(f"### A/H 税后股息性价比对比（港元/人民币汇率 = {args.fx:.2f}）\n")
        print("| 标的 | A/H 溢价 | 红利税(打平线) | A 股税后股息 | H 股税前 | H 股税后 | 税后差值(H−A) | 结论 |")
        print("| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |")
        for r in rows:
            print(
                f"| **{r['name']}** (`{r['a_code']}/{r['h_code']}`) | {r['ah_premium']:+.1f}% | "
                f"{r['tax']}% ({r['breakeven']:.1f}%) | {r['a_yield']:.2f}% | {r['h_gross']:.2f}% | "
                f"**{r['h_net']:.2f}%** | **`{r['spread']:+.2f}%`** | {r['verdict']} |"
            )
    else:
        print("=" * 102)
        print(f"A/H 税后股息性价比扫描（汇率 HKD/CNY = {args.fx:.2f}；A 股按持股 >1 年 0% 红利税核算）")
        print("-" * 102)
        print(
            f"{'标的':<10s} {'A/H溢价':>8s} {'税率(打平线)':>13s} {'A股税后':>8s} "
            f"{'H股税前':>8s} {'H股税后':>8s} {'差值(H-A)':>10s}  {'结论'}"
        )
        for r in rows:
            print(
                f"{str(r['name']):<8s} {float(r['ah_premium']):>+7.1f}% "
                f"{int(r['tax']):>4d}%({float(r['breakeven']):>4.1f}%) "
                f"{float(r['a_yield']):>7.2f}% {float(r['h_gross']):>7.2f}% "
                f"{float(r['h_net']):>7.2f}% {float(r['spread']):>+9.2f}%  {r['verdict']}"
            )
    print("\n> 提示：部分公募港股通 ETF 或保险机构存在税收架构差异；个人直接买港股通个股请务必按 20%/28% 扣税核算。")


if __name__ == "__main__":
    main()
