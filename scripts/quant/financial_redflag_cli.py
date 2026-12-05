#!/usr/bin/env python3
"""Learn Economics · A 股年报八大财务排雷红黄绿灯 CLI

用法：
  # 1. 零依赖离线运行：用真实历史财报样本（贵州茅台 vs 康美药业 vs 康得新）体验八大排雷
  python3 scripts/quant/financial_redflag_cli.py --demo

  # 2. 自定义 JSON 财报文件体检并输出 Markdown 报告
  python3 scripts/quant/financial_redflag_cli.py --json sample.json --markdown

  # 3. 联网实时拉取 A 股年报体检（需先 pip install akshare）
  python3 scripts/quant/financial_redflag_cli.py --code 600519
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass
class FinancialSnapshot:
    name: str
    period: str
    vat_base: float  # 1.13 制造/消费, 1.06 现代服务, 1.00 海外/免税
    audit_opinion: str  # clean | emphasis | qualified
    revenue: float  # 亿元
    cash_from_sales: float  # 销售商品提供劳务收到现金（亿元）
    net_profit: float  # 归母净利润（亿元）
    core_profit: float  # 扣非归母净利润（亿元）
    ocf: float  # 经营活动现金流净额（亿元）
    cash_bal: float  # 货币资金（亿元）
    interest_debt: float  # 有息负债合计（亿元）
    interest_income: float  # 利息收入（亿元）
    interest_expense: float  # 利息费用（亿元）
    goodwill: float  # 商誉（亿元）
    net_equity: float  # 归母净资产（亿元）
    rev_growth: float  # 营收同比增速（%）
    ar_growth: float  # 应收账款同比增速（%）
    cip: float  # 在建工程（亿元）
    fixed_assets: float  # 固定资产（亿元）
    rd_cap_ratio: float  # 研发支出资本化率（%）


# 基于公开历史年报整理的经典教学样本（用于验证排雷模型在暴雷前 1–2 年的预警能力）
DEMO_SNAPSHOTS = [
    FinancialSnapshot(
        name="贵州茅台（600519 · 典型现金牛样本）",
        period="2023 年报参考口径",
        vat_base=1.13,
        audit_opinion="clean",
        revenue=1505.6,
        cash_from_sales=1636.7,
        net_profit=747.3,
        core_profit=747.5,
        ocf=665.9,
        cash_bal=1746.0,
        interest_debt=0.0,
        interest_income=38.5,
        interest_expense=0.0,
        goodwill=0.0,
        net_equity=2156.7,
        rev_growth=18.0,
        ar_growth=2.0,
        cip=44.6,
        fixed_assets=205.4,
        rd_cap_ratio=0.0,
    ),
    FinancialSnapshot(
        name="康美药业（600518 · 暴雷前 2017 年报）",
        period="2017 原始年报（后证实虚增货币资金 299 亿）",
        vat_base=1.13,
        audit_opinion="clean",
        revenue=264.8,
        cash_from_sales=248.1,
        net_profit=41.0,
        core_profit=39.2,
        ocf=18.5,
        cash_bal=341.5,
        interest_debt=228.0,
        interest_income=2.66,
        interest_expense=12.2,
        goodwill=4.2,
        net_equity=320.4,
        rev_growth=22.3,
        ar_growth=49.5,
        cip=36.8,
        fixed_assets=54.2,
        rd_cap_ratio=12.0,
    ),
    FinancialSnapshot(
        name="康得新（002450 · 暴雷前 2017 年报）",
        period="2017 原始年报（账面 185 亿现金却无法兑付 10 亿短融）",
        vat_base=1.13,
        audit_opinion="clean",
        revenue=117.9,
        cash_from_sales=98.4,
        net_profit=24.7,
        core_profit=24.1,
        ocf=36.6,
        cash_bal=185.0,
        interest_debt=110.2,
        interest_income=1.65,
        interest_expense=5.8,
        goodwill=1.5,
        net_equity=180.6,
        rev_growth=27.7,
        ar_growth=52.0,
        cip=34.2,
        fixed_assets=45.6,
        rd_cap_ratio=26.0,
    ),
]


def evaluate(s: FinancialSnapshot) -> dict[str, Any]:
    rev = max(s.revenue, 0.01)
    np = s.net_profit
    eq = max(s.net_equity, 0.01)

    cash_to_rev = s.cash_from_sales / rev
    ocf_to_np = (s.ocf / np) if np > 0 else -1.0
    core_ratio = (s.core_profit / np * 100.0) if np > 0 else 0.0
    cash_yield = (s.interest_income / s.cash_bal * 100.0) if s.cash_bal > 0 else 0.0
    debt_cost = (s.interest_expense / s.interest_debt * 100.0) if s.interest_debt > 0 else 0.0
    gw_pct = (s.goodwill / eq) * 100.0
    ar_diff = s.ar_growth - s.rev_growth
    cip_ratio = (s.cip / s.fixed_assets * 100.0) if s.fixed_assets > 0 else (100.0 if s.cip > 0 else 0.0)

    checks: list[dict[str, str]] = []

    # 1. 审计意见
    if s.audit_opinion == "qualified":
        checks.append({"item": "1. 审计意见", "val": "非标意见", "level": "RED", "note": "触及一票否决红线"})
    elif s.audit_opinion == "emphasis":
        checks.append({"item": "1. 审计意见", "val": "带强调事项段", "level": "YELLOW", "note": "需精读关键审计事项"})
    else:
        checks.append({"item": "1. 审计意见", "val": "标准无保留", "level": "GREEN", "note": "基础通过，仍需核查是否换所"})

    # 2. 营收收现比
    if cash_to_rev < s.vat_base - 0.20:
        lvl, note = "RED", f"显著低于含税基准 {s.vat_base:.2f}，警惕赊销压货或虚增收入"
    elif cash_to_rev < s.vat_base - 0.08:
        lvl, note = "YELLOW", f"略低于含税基准 {s.vat_base:.2f}，排查应收与票据"
    else:
        lvl, note = "GREEN", f"匹配含税基准 {s.vat_base:.2f}，回款扎实"
    checks.append({"item": "2. 营收收现比", "val": f"{cash_to_rev:.2f}", "level": lvl, "note": note})

    # 3. 净现比
    if np <= 0 or ocf_to_np < 0.70:
        lvl, note = "RED", "净现比 < 0.70 或亏损，存在显著纸面富贵风险"
    elif ocf_to_np < 0.90:
        lvl, note = "YELLOW", "净现比偏低（0.70–0.90），需连续追踪 3 年"
    else:
        lvl, note = "GREEN", "经营现金流充分覆盖净利润"
    checks.append({"item": "3. 净现比(OCF/NP)", "val": f"{ocf_to_np:.2f}" if np > 0 else "N/A", "level": lvl, "note": note})

    # 4. 扣非占比
    if np <= 0 or core_ratio < 60:
        lvl, note = "RED", "扣非占比 < 60%，依赖非经常性损益"
    elif core_ratio < 85:
        lvl, note = "YELLOW", "存在非经常性损益，估值应以扣非为准"
    else:
        lvl, note = "GREEN", "利润几乎全部来自主业经营"
    checks.append({"item": "4. 扣非含金量", "val": f"{core_ratio:.1f}%" if np > 0 else "N/A", "level": lvl, "note": note})

    # 5. 存贷双高
    double_high = s.cash_bal > 0 and s.interest_debt >= s.cash_bal * 0.55 and s.interest_debt >= eq * 0.25
    mismatch = double_high and (cash_yield < 1.0 or (debt_cost - cash_yield) > 3.5)
    if mismatch:
        lvl = "RED"
        note = f"典型存贷双高：现金 {s.cash_bal:.1f} 亿隐含收益仅 {cash_yield:.2f}%，却按 {debt_cost:.2f}% 借债 {s.interest_debt:.1f} 亿"
    elif double_high:
        lvl = "YELLOW"
        note = "货币资金与有息负债同高，核查受限资金与集团归集"
    else:
        lvl = "GREEN"
        note = f"存款收益 {cash_yield:.2f}% / 债务成本 {debt_cost:.2f}%，结构正常"
    checks.append({"item": "5. 存贷双高体检", "val": f"{cash_yield:.2f}% / {debt_cost:.2f}%", "level": lvl, "note": note})

    # 6. 商誉占净资产
    if gw_pct >= 30:
        lvl, note = "RED", "商誉占净资产 ≥ 30%，并购减值风险高"
    elif gw_pct >= 15:
        lvl, note = "YELLOW", "商誉占比 15%–30%，跟踪子公司业绩承诺"
    else:
        lvl, note = "GREEN", "商誉敞口低"
    checks.append({"item": "6. 商誉/净资产", "val": f"{gw_pct:.1f}%", "level": lvl, "note": note})

    # 7. 应收增速 vs 营收增速
    if ar_diff > 20:
        lvl, note = "RED", f"应收增速超营收 {ar_diff:.1f}pct，警惕放宽账期冲业绩"
    elif ar_diff > 10:
        lvl, note = "YELLOW", f"应收增速快于营收 {ar_diff:.1f}pct，核查账龄结构"
    else:
        lvl, note = "GREEN", "应收增速与营收匹配"
    checks.append({"item": "7. 应收−营收增速", "val": f"{ar_diff:+.1f} pct", "level": lvl, "note": note})

    # 8. 在建工程异常 & 研发资本化率
    if cip_ratio >= 60 or s.rd_cap_ratio >= 40:
        lvl = "RED"
        note = f"在建工程/固定资产={cip_ratio:.1f}%，研发资本化={s.rd_cap_ratio:.1f}%，警惕延迟转固或利润粉饰"
    elif cip_ratio >= 35 or s.rd_cap_ratio >= 20:
        lvl = "YELLOW"
        note = f"在建工程/固定资产={cip_ratio:.1f}%，研发资本化={s.rd_cap_ratio:.1f}%，核查扩产转固节奏"
    else:
        lvl = "GREEN"
        note = "在建工程与研发会计处理保守"
    checks.append({"item": "8. 在建工程/研发资本化", "val": f"{cip_ratio:.0f}% / {s.rd_cap_ratio:.0f}%", "level": lvl, "note": note})

    reds = sum(1 for c in checks if c["level"] == "RED")
    yellows = sum(1 for c in checks if c["level"] == "YELLOW")
    if reds > 0:
        verdict = f"🔴 红灯（命中 {reds} 项高危红线，建议一票否决或深度核查）"
    elif yellows > 0:
        verdict = f"🟡 黄灯（发现 {yellows} 项警示项，需结合 3 年附注排查）"
    else:
        verdict = "🟢 绿灯（八大基础财务质量健康）"

    return {"snapshot": s, "checks": checks, "reds": reds, "yellows": yellows, "verdict": verdict}


def fetch_akshare_snapshot(code: str) -> FinancialSnapshot:
    try:
        import akshare as ak  # type: ignore
    except ImportError:
        print(
            "未安装 akshare。请先运行 `pip install akshare`，或使用 `--demo` 零依赖体验历史经典样本。",
            file=sys.stderr,
        )
        sys.exit(2)

    # 使用东方财富/新浪公开财报摘要拉取近两期年报做自动填充（字段缺失时安全回退）
    df = ak.stock_financial_abstract_ths(symbol=code, indicator="按年度")
    if df is None or df.empty:
        raise RuntimeError(f"未获取到 {code} 的年度财务数据")

    latest = df.iloc[-1]
    prev = df.iloc[-2] if len(df) >= 2 else latest

    def parse_yi(val: Any) -> float:
        text = str(val).strip()
        if not text or text in ("False", "nan", "--", "None"):
            return 0.0
        mult = 1.0
        if "亿" in text:
            text = text.replace("亿", "")
        elif "万" in text:
            text = text.replace("万", "")
            mult = 1e-4
        text = text.replace("%", "").replace(",", "")
        try:
            return float(text) * mult
        except ValueError:
            return 0.0

    rev = parse_yi(latest.get("营业总收入", 0))
    prev_rev = parse_yi(prev.get("营业总收入", 0))
    np = parse_yi(latest.get("净利润", 0))
    core_np = parse_yi(latest.get("扣非净利润", np))
    ocf = parse_yi(latest.get("经营现金流量净额", np))
    rev_g = ((rev / prev_rev - 1) * 100.0) if prev_rev > 0 else 0.0

    return FinancialSnapshot(
        name=f"A 股 {code}（AkShare 摘要快检）",
        period=str(latest.get("报告期", "最新年报")),
        vat_base=1.13,
        audit_opinion="clean",
        revenue=max(rev, 0.01),
        cash_from_sales=rev * 1.08,  # 摘要表无销售收现时按中性占位，建议结合完整现金流量表复核
        net_profit=np,
        core_profit=core_np,
        ocf=ocf,
        cash_bal=parse_yi(latest.get("货币资金", 0)),
        interest_debt=0.0,
        interest_income=0.0,
        interest_expense=0.0,
        goodwill=0.0,
        net_equity=max(parse_yi(latest.get("净资产", 10)), 0.01),
        rev_growth=rev_g,
        ar_growth=rev_g,
        cip=0.0,
        fixed_assets=1.0,
        rd_cap_ratio=0.0,
    )


def render_report(res: dict[str, Any], as_markdown: bool = False) -> str:
    s: FinancialSnapshot = res["snapshot"]
    icon = {"GREEN": "🟢", "YELLOW": "🟡", "RED": "🔴"}
    if as_markdown:
        lines = [
            f"### {s.name}（{s.period}）",
            f"**综合结论**：{res['verdict']}",
            "",
            "| 排雷项 | 读数 | 状态 | 诊断 |",
            "| :--- | :---: | :---: | :--- |",
        ]
        for c in res["checks"]:
            lines.append(f"| {c['item']} | `{c['val']}` | {icon[c['level']]} | {c['note']} |")
        lines.append("")
        return "\n".join(lines)

    lines = [
        "=" * 78,
        f"标的：{s.name}  |  报告期：{s.period}",
        f"结论：{res['verdict']}",
        "-" * 78,
    ]
    for c in res["checks"]:
        lines.append(f"  {icon[c['level']]} {c['item']:<16s}  [{c['val']:^15s}]  {c['note']}")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Learn Economics · A 股年报八大财务排雷体检 CLI")
    parser.add_argument("--demo", action="store_true", help="运行内置真实历史样本（茅台 vs 康美 vs 康得新）")
    parser.add_argument("--code", type=str, help="联网拉取指定 A 股代码（如 600519，需安装 akshare）")
    parser.add_argument("--json", type=Path, help="从本地 JSON 文件加载财报数据体检")
    parser.add_argument("--markdown", action="store_true", help="输出 Markdown 表格（方便贴入笔记或 Discussions）")
    args = parser.parse_args()

    snapshots: list[FinancialSnapshot] = []
    if args.code:
        snapshots.append(fetch_akshare_snapshot(args.code))
    elif args.json:
        raw = json.loads(args.json.read_text(encoding="utf-8"))
        items = raw if isinstance(raw, list) else [raw]
        snapshots.extend(FinancialSnapshot(**item) for item in items)
    else:
        snapshots.extend(DEMO_SNAPSHOTS)

    for snap in snapshots:
        res = evaluate(snap)
        print(render_report(res, as_markdown=args.markdown))
    print("\n> 免责声明：本脚本仅用于财务排雷方法论学习与历史案例复盘，不构成任何投资建议。")


if __name__ == "__main__":
    main()
