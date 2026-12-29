#!/usr/bin/env python3
"""Generate dark-theme SVG infographics for the L0/L1 curriculum lessons.

Reuses `svg_wrap` and the shared palette/fonts from `scripts/generate_diagrams.py`
(Python 3 stdlib only). Idempotent: running with `--stage L0` (or later
`--stage L1`) always writes the same deterministic SVG files.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from generate_diagrams import OUT_DIR, svg_wrap  # noqa: E402


def build_l0() -> dict[str, str]:
    svgs: dict[str, str] = {}

    # 1. 家庭资产负债表与现金流量表
    svgs["l0-household-balance-sheet.svg"] = svg_wrap(
        "家庭财务两张表：资产负债表（存量）× 现金流量表（流量）",
        "一张拍「此刻有多少钱、欠多少钱」，一张记「每个月钱从哪来、到哪去」；两张表一起看才算看清家庭全貌",
        """    <!-- Left: Balance Sheet -->
    <rect x="32" y="76" width="440" height="286" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="50" y="102" fill="#38bdf8" font-size="14" font-weight="700">表 1 · 资产负债表（某月 1 日快照 · 存量）</text>
    <rect x="50" y="116" width="404" height="30" rx="6" fill="#0d221c" stroke="#10b981" stroke-opacity="0.6"/>
    <text x="62" y="136" fill="#6ee7b7" font-size="12" font-weight="700">恒等式：资产 − 负债 = 净资产</text>

    <text x="52" y="172" fill="#f8fafc" font-size="12.5" font-weight="700">资产（我拥有什么）</text>
    <text x="52" y="194" fill="#cbd5e1" font-size="11.5">房产 300 万 · 存款 20 万 · 基金 10 万 · 车 12 万 · 其他 3 万</text>
    <text x="442" y="194" text-anchor="end" fill="#34d399" font-size="12" font-weight="700">345 万</text>
    <line x1="50" y1="206" x2="454" y2="206" stroke="#334155"/>

    <text x="52" y="230" fill="#f8fafc" font-size="12.5" font-weight="700">负债（我欠谁钱）</text>
    <text x="52" y="252" fill="#cbd5e1" font-size="11.5">房贷余额 180 万 · 车贷 6 万 · 信用卡待还 1 万</text>
    <text x="442" y="252" text-anchor="end" fill="#f87171" font-size="12" font-weight="700">187 万</text>
    <line x1="50" y1="264" x2="454" y2="264" stroke="#334155"/>

    <rect x="50" y="278" width="404" height="66" rx="8" fill="#172033" stroke="#38bdf8" stroke-opacity="0.6"/>
    <text x="64" y="302" fill="#7dd3fc" font-size="12.5" font-weight="700">净资产 = 345 − 187 = 158 万</text>
    <text x="64" y="324" fill="#cbd5e1" font-size="11.5">资产负债率 = 187 ÷ 345 ≈ 54.2%（负债占资产的比例）</text>

    <!-- Right: Cash Flow -->
    <rect x="488" y="76" width="440" height="286" rx="12" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <text x="506" y="102" fill="#34d399" font-size="14" font-weight="700">表 2 · 月度现金流量表（当月 · 流量）</text>
    <rect x="506" y="116" width="404" height="30" rx="6" fill="#172033" stroke="#38bdf8" stroke-opacity="0.6"/>
    <text x="518" y="136" fill="#7dd3fc" font-size="12" font-weight="700">恒等式：月结余 = 到手收入 − 当月总支出</text>

    <!-- Flow bars -->
    <text x="508" y="172" fill="#f8fafc" font-size="12" font-weight="700">到手收入 25,000 元</text>
    <rect x="508" y="180" width="380" height="18" rx="4" fill="#1e293b"/>
    <rect x="508" y="180" width="380" height="18" rx="4" fill="#38bdf8" fill-opacity="0.8"/>

    <text x="508" y="222" fill="#f8fafc" font-size="12" font-weight="700">总支出 21,500 元（刚性 18,500 + 弹性 3,000）</text>
    <rect x="508" y="230" width="380" height="18" rx="4" fill="#1e293b"/>
    <rect x="508" y="230" width="281" height="18" rx="4" fill="#f59e0b" fill-opacity="0.85"/>
    <rect x="789" y="230" width="46" height="18" rx="4" fill="#fbbf24" fill-opacity="0.55"/>
    <text x="861" y="243" text-anchor="middle" fill="#6ee7b7" font-size="10" font-weight="700">结余</text>

    <text x="508" y="272" fill="#6ee7b7" font-size="12" font-weight="700">月结余 3,500 元 → 月结余率 = 3,500 ÷ 25,000 = 14%</text>
    <rect x="506" y="286" width="404" height="58" rx="8" fill="#0d221c" stroke="#10b981" stroke-opacity="0.6"/>
    <text x="520" y="310" fill="#a7f3d0" font-size="11.5" font-weight="700">房贷 8,000 = 利息 5,000（消费） + 本金 3,000（还债）</text>
    <text x="520" y="330" fill="#cbd5e1" font-size="11">现金流里都要付出去；但还本金让负债减少，不是「消费掉」</text>

    <!-- Bottom takeaway -->
    <rect x="32" y="378" width="896" height="44" rx="10" fill="#1e1b10" stroke="#f59e0b"/>
    <text x="480" y="398" text-anchor="middle" fill="#fbbf24" font-size="12.5" font-weight="700">先分清「存量 vs 流量」，再看「本金 vs 利息」：多数家庭不是赚得少，而是没算过结余率与真实净资产</text>
    <text x="480" y="414" text-anchor="middle" fill="#cbd5e1" font-size="11">教育内容，不构成投资建议；以上为教学示例数字，请代入自己的真实账单</text>""",
        aria="家庭资产负债表与现金流量表示意图，展示资产345万、负债187万、净资产158万，以及月收入25000、支出21500、结余率14%",
    )

    # 2. 应急金、保险与负债红线
    svgs["l0-emergency-fund-and-debt-lines.svg"] = svg_wrap(
        "安全垫三道防线：应急金覆盖月数 × 保险兜底 × 负债红线",
        "先给生活装上缓冲器再谈收益：现金扛小波动，保险扛大事故，负债红线防止收入中断时全线崩盘",
        """    <!-- Formula Banner -->
    <rect x="32" y="76" width="896" height="62" rx="12" fill="#0d221c" stroke="#10b981" stroke-width="1.5"/>
    <text x="480" y="102" text-anchor="middle" fill="#34d399" font-size="14.5" font-weight="700">应急金覆盖月数 = 随时可取用的现金 ÷ 家庭月刚性支出</text>
    <text x="480" y="126" text-anchor="middle" fill="#cbd5e1" font-size="11.5">基准账单示例：45,000 ÷ 18,500 ≈ 2.43 个月 → 距 6 个月目标 111,000 还差 66,000（按结余 3,500/月需约 19 个月补齐）</text>

    <!-- Three Defense Cards -->
    <rect x="32" y="156" width="286" height="204" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="175" y="182" text-anchor="middle" fill="#38bdf8" font-size="14" font-weight="700">防线 1 · 应急金</text>
    <text x="48" y="210" fill="#f8fafc" font-size="12" font-weight="600">目标：3–6 个月刚性开支</text>
    <text x="48" y="230" fill="#cbd5e1" font-size="11.5">单收入 / 自由职业：6–12 个月</text>
    <line x1="48" y1="244" x2="302" y2="244" stroke="#334155"/>
    <text x="48" y="266" fill="#6ee7b7" font-size="11.5" font-weight="700">允许放：活期、货币基金、短债</text>
    <text x="48" y="288" fill="#fca5a5" font-size="11.5" font-weight="700">严禁放：股票、权益基金、封闭理财</text>
    <text x="48" y="314" fill="#94a3b8" font-size="11">理由：失业和生病往往同时撞上</text>
    <text x="48" y="334" fill="#94a3b8" font-size="11">市场下跌，急用钱只能割在最低点</text>

    <rect x="337" y="156" width="286" height="204" rx="12" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <text x="480" y="182" text-anchor="middle" fill="#34d399" font-size="14" font-weight="700">防线 2 · 基础保障</text>
    <text x="353" y="210" fill="#f8fafc" font-size="12" font-weight="600">先保「一次就扛不住」的损失</text>
    <text x="353" y="234" fill="#cbd5e1" font-size="11.5">① 社保 / 医保（基础底盘）</text>
    <text x="353" y="256" fill="#cbd5e1" font-size="11.5">② 百万医疗险（大额住院费）</text>
    <text x="353" y="278" fill="#cbd5e1" font-size="11.5">③ 意外险（伤残 / 身故）</text>
    <text x="353" y="300" fill="#cbd5e1" font-size="11.5">④ 定期寿险（有房贷 / 抚养责任）</text>
    <text x="353" y="330" fill="#fbbf24" font-size="11" font-weight="600">勿用返还型 / 理财型保险替代保障</text>

    <rect x="642" y="156" width="286" height="204" rx="12" fill="#0f172a" stroke="#ef4444" stroke-width="1.5"/>
    <text x="785" y="182" text-anchor="middle" fill="#f87171" font-size="14" font-weight="700">防线 3 · 负债红线</text>
    <text x="658" y="210" fill="#f8fafc" font-size="12" font-weight="600">月供 ÷ 月到手收入 ≤ 35%–40%</text>
    <text x="658" y="232" fill="#cbd5e1" font-size="11.5">压力假设：11,700 ÷ 25,000 = 46.8%（越线）</text>
    <line x1="658" y1="246" x2="912" y2="246" stroke="#334155"/>
    <text x="658" y="268" fill="#fca5a5" font-size="11.5" font-weight="700">优先清：信用卡分期 / 消费贷 / 网贷</text>
    <text x="658" y="288" fill="#cbd5e1" font-size="11">月费率 0.6%（名义 7.2%）→</text>
    <text x="658" y="304" fill="#cbd5e1" font-size="11">按 IRR 实际年化约 13%–14%</text>
    <text x="658" y="324" fill="#34d399" font-size="11.5" font-weight="600">红线：绝不借高息钱去投资</text>
    <text x="658" y="344" fill="#94a3b8" font-size="11">应急金不是「备用杠杆额度」</text>

    <!-- Bottom lever warning -->
    <rect x="32" y="378" width="896" height="44" rx="10" fill="#2b1215" stroke="#ef4444" stroke-width="1.3"/>
    <text x="480" y="398" text-anchor="middle" fill="#fca5a5" font-size="12.5" font-weight="700">反面警示：A 股两融 150% 警戒 / 130% 强平线，满额 2 倍杠杆约跌 35% 即被强平在底部</text>
    <text x="480" y="414" text-anchor="middle" fill="#cbd5e1" font-size="11">右侧「杠杆与强平代价测算」可亲手验证：保证金不是应急金，而是会放大损失的负债端</text>""",
        aria="应急金、保险与负债红线三道防线示意图，含应急金覆盖月数公式与两融强平警示",
    )

    # 3. 复利、通胀与真实购买力
    svgs["l0-compound-and-inflation.svg"] = svg_wrap(
        "复利与通胀：同一笔钱的两条时间曲线",
        "名义账户数字在长大，物价也在长大；只有扣掉通胀后剩下的购买力，才是财富真正增加的部分",
        """    <!-- Left: Compound Growth -->
    <rect x="32" y="76" width="440" height="286" rx="12" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <text x="50" y="102" fill="#34d399" font-size="14" font-weight="700">引擎 A · 复利：终值 = 本金 × (1 + r)ⁿ</text>
    <text x="50" y="124" fill="#94a3b8" font-size="11.5">示例：10 万元 · 名义年化 5% · 20 年（教学假设，非承诺）</text>

    <!-- Stepped bars -->
    <text x="50" y="158" fill="#cbd5e1" font-size="11.5">第 0 年</text>
    <rect x="118" y="144" width="40" height="20" rx="4" fill="#10b981" fill-opacity="0.5"/>
    <text x="166" y="159" fill="#e2e8f0" font-size="11.5">10.0 万</text>

    <text x="50" y="198" fill="#cbd5e1" font-size="11.5">第 10 年</text>
    <rect x="118" y="184" width="66" height="20" rx="4" fill="#10b981" fill-opacity="0.7"/>
    <text x="192" y="199" fill="#6ee7b7" font-size="11.5">16.3 万（+6.3 万）</text>

    <text x="50" y="238" fill="#cbd5e1" font-size="11.5">第 20 年</text>
    <rect x="118" y="224" width="106" height="20" rx="4" fill="#10b981"/>
    <text x="232" y="239" fill="#34d399" font-size="12" font-weight="700">26.5 万（后 10 年 +10.2 万）</text>

    <rect x="50" y="264" width="404" height="82" rx="8" fill="#0d221c" stroke="#10b981" stroke-opacity="0.6"/>
    <text x="64" y="288" fill="#6ee7b7" font-size="12" font-weight="700">后半程更陡：利息开始给利息打工</text>
    <text x="64" y="310" fill="#cbd5e1" font-size="11.5">72 法则：年化 r% 翻倍约需 72 ÷ r 年（6% ≈ 12 年）</text>
    <text x="64" y="332" fill="#94a3b8" font-size="11">前提是「不中断、不中途挪用、不付高摩擦成本」</text>

    <!-- Right: Inflation -->
    <rect x="488" y="76" width="440" height="286" rx="12" fill="#0f172a" stroke="#ef4444" stroke-width="1.5"/>
    <text x="506" y="102" fill="#f87171" font-size="14" font-weight="700">引擎 B · 通胀：购买力 = 1 ÷ (1 + π)ⁿ</text>
    <text x="506" y="124" fill="#94a3b8" font-size="11.5">示例：通胀 3% 持续 20 年</text>

    <text x="506" y="160" fill="#cbd5e1" font-size="12">今天 100 元能买的一篮商品，20 年后要花</text>
    <text x="506" y="186" fill="#fca5a5" font-size="17" font-weight="800">100 × 1.03²⁰ ≈ 180.6 元</text>

    <text x="506" y="218" fill="#cbd5e1" font-size="12">反过来看，20 年后 100 元只值今天的</text>
    <text x="506" y="244" fill="#fbbf24" font-size="17" font-weight="800">100 ÷ 1.806 ≈ 55.4 元</text>

    <rect x="506" y="264" width="404" height="82" rx="8" fill="#2b1215" stroke="#ef4444" stroke-opacity="0.6"/>
    <text x="520" y="288" fill="#fca5a5" font-size="12" font-weight="700">折回今天购买力：26.5 万 ÷ 1.806 ≈ 14.7 万</text>
    <text x="520" y="310" fill="#cbd5e1" font-size="11.5">看似涨了 165%，真实购买力只涨约 47%</text>
    <text x="520" y="332" fill="#94a3b8" font-size="11">CPI 是平均数；个人感受还受房租、医疗、教育权重影响</text>

    <!-- Bottom formula -->
    <rect x="32" y="378" width="896" height="44" rx="10" fill="#172033" stroke="#38bdf8" stroke-width="1.3"/>
    <text x="480" y="398" text-anchor="middle" fill="#7dd3fc" font-size="12.5" font-weight="700">精确真实收益 = (1 + 名义收益) ÷ (1 + 通胀) − 1；5% 与 3% 相乘相除 ≈ 1.94%（不是简单相减的 2%）</text>
    <text x="480" y="414" text-anchor="middle" fill="#cbd5e1" font-size="11">任何「保本且远超通胀」的承诺都要先问：风险由谁承担？详见 L0 第 5 课防骗清单</text>""",
        aria="复利与通胀对比示意图，展示10万按5%复利20年变26.5万，扣除3%通胀后真实购买力约14.7万",
    )

    # 4. 风险、波动与回撤
    svgs["l0-risk-volatility-drawdown.svg"] = svg_wrap(
        "回撤的不对称数学：跌得越深，回本越难",
        "所需回本涨幅 = 1 ÷ (1 − 回撤) − 1；亏损 50% 需要翻倍才能打平，所以控制回撤比追逐高收益更重要",
        """    <!-- Left: Drawdown Recovery Table -->
    <rect x="32" y="76" width="510" height="286" rx="12" fill="#0f172a" stroke="#ef4444" stroke-width="1.5"/>
    <text x="50" y="102" fill="#f87171" font-size="14" font-weight="700">回撤 d → 回本所需涨幅 1 / (1 − d) − 1</text>
    <text x="50" y="124" fill="#94a3b8" font-size="11.5">分子是「回本」，分母却越跌越小：两者不是对称的</text>

    <!-- Table rows -->
    <text x="52" y="156" fill="#cbd5e1" font-size="12">跌 10%</text>
    <rect x="136" y="143" width="44" height="18" rx="4" fill="#f59e0b" fill-opacity="0.6"/>
    <text x="190" y="157" fill="#fbbf24" font-size="12" font-weight="700">需涨 11.1%</text>

    <text x="52" y="190" fill="#cbd5e1" font-size="12">跌 20%</text>
    <rect x="136" y="177" width="88" height="18" rx="4" fill="#f59e0b" fill-opacity="0.7"/>
    <text x="234" y="191" fill="#fbbf24" font-size="12" font-weight="700">需涨 25.0%</text>

    <text x="52" y="224" fill="#cbd5e1" font-size="12">跌 30%</text>
    <rect x="136" y="211" width="151" height="18" rx="4" fill="#ef4444" fill-opacity="0.65"/>
    <text x="297" y="225" fill="#fca5a5" font-size="12" font-weight="700">需涨 42.9%</text>

    <text x="52" y="258" fill="#f8fafc" font-size="12" font-weight="700">跌 50%</text>
    <rect x="136" y="245" width="256" height="18" rx="4" fill="#ef4444" fill-opacity="0.85"/>
    <text x="402" y="259" fill="#fecaca" font-size="12" font-weight="800">需涨 100%</text>

    <text x="52" y="292" fill="#f8fafc" font-size="12" font-weight="700">跌 70%</text>
    <rect x="136" y="279" width="250" height="18" rx="4" fill="#b91c1c"/>
    <text x="396" y="293" fill="#fee2e2" font-size="11.5" font-weight="800">需涨 233.3%</text>

    <rect x="50" y="314" width="474" height="34" rx="6" fill="#1e293b"/>
    <text x="287" y="336" text-anchor="middle" fill="#cbd5e1" font-size="11.5">10 万 → 跌 30% 剩 7 万 → 涨 30% 只有 9.1 万（净亏 9%）</text>

    <!-- Right: Volatility Drag & Risk Capacity -->
    <rect x="558" y="76" width="370" height="286" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="576" y="102" fill="#38bdf8" font-size="14" font-weight="700">两个必须分清的概念</text>

    <rect x="576" y="118" width="334" height="104" rx="10" fill="#2b1215" stroke="#ef4444" stroke-opacity="0.6"/>
    <text x="590" y="142" fill="#fca5a5" font-size="12.5" font-weight="700">① 波动拖累：涨跌幅交替也会亏钱</text>
    <text x="590" y="166" fill="#e2e8f0" font-size="11.5">+30% 再 −30%：1.3 × 0.7 = 0.91（−9%）</text>
    <text x="590" y="188" fill="#cbd5e1" font-size="11.5">算术平均 0%，几何年化却约 −4.6%</text>
    <text x="590" y="210" fill="#fbbf24" font-size="11" font-weight="600">波动越大，复利被「抽税」越重</text>

    <rect x="576" y="234" width="334" height="112" rx="10" fill="#0d221c" stroke="#10b981" stroke-opacity="0.6"/>
    <text x="590" y="258" fill="#6ee7b7" font-size="12.5" font-weight="700">② 风险容量：由「用钱期限」决定</text>
    <text x="590" y="282" fill="#e2e8f0" font-size="11.5">能承受波动 ≠ 必须承受波动</text>
    <text x="590" y="304" fill="#cbd5e1" font-size="11.5">明天要交首付的钱，哪怕只跌 5% 也不能赌</text>
    <text x="590" y="328" fill="#34d399" font-size="11.5" font-weight="600">解法：先隔离短期刚需，再谈长期波动</text>

    <!-- Bottom A/H rules -->
    <rect x="32" y="378" width="896" height="44" rx="10" fill="#1e1b10" stroke="#f59e0b" stroke-width="1.3"/>
    <text x="480" y="398" text-anchor="middle" fill="#fbbf24" font-size="12.5" font-weight="700">本土提醒：A 股 T+1 与涨跌停（主板 ±10% / 双创 ±20%）不等于没有大回撤；港股无涨跌幅限制</text>
    <text x="480" y="414" text-anchor="middle" fill="#cbd5e1" font-size="11">连续跌停可能卖不出去，港股还可能遇上合股供股——规则只改变路径，不改变亏损数学</text>""",
        aria="回撤恢复涨幅对照图，展示跌10%、20%、30%、50%、70%分别需涨11.1%、25%、42.9%、100%、233.3%才能回本",
    )

    # 5. 账户、交易规则与防骗
    svgs["l0-accounts-rules-and-scams.svg"] = svg_wrap(
        "正规账户与交易规则地图 + 三条防骗红线",
        "券商、基金、银行各有牌照与存管路径；看不懂规则、核不了牌照、把验证码交给别人，是新手最贵的三种错误",
        """    <!-- Left: Account & License -->
    <rect x="32" y="76" width="434" height="286" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="50" y="102" fill="#38bdf8" font-size="14" font-weight="700">先分辨账户，再分辨产品</text>

    <rect x="50" y="116" width="398" height="46" rx="8" fill="#0d221c" stroke="#10b981" stroke-opacity="0.6"/>
    <text x="62" y="136" fill="#6ee7b7" font-size="12" font-weight="700">证券账户（A 股 / 港股通）</text>
    <text x="62" y="154" fill="#cbd5e1" font-size="11">持牌券商开户 · 客户资金银行第三方存管 · 本人银行卡进出</text>

    <rect x="50" y="170" width="398" height="46" rx="8" fill="#172033" stroke="#38bdf8" stroke-opacity="0.6"/>
    <text x="62" y="190" fill="#7dd3fc" font-size="12" font-weight="700">基金账户 / 银行理财账户</text>
    <text x="62" y="208" fill="#cbd5e1" font-size="11">基金销售牌照 · 理财净值化（R1–R5），不承诺保本保收益</text>

    <rect x="50" y="224" width="398" height="46" rx="8" fill="#1e1b10" stroke="#f59e0b" stroke-opacity="0.6"/>
    <text x="62" y="244" fill="#fbbf24" font-size="12" font-weight="700">社保 / 个人养老金 / 香港强积金 MPF</text>
    <text x="62" y="262" fill="#cbd5e1" font-size="11">制度性专款：有封闭期或领取条件，不能当应急金</text>

    <rect x="50" y="282" width="398" height="66" rx="8" fill="#111827" stroke="#334155"/>
    <text x="64" y="306" fill="#f8fafc" font-size="12" font-weight="700">核验动作（开户前 3 分钟）</text>
    <text x="64" y="326" fill="#cbd5e1" font-size="11">内地查证监会持牌名录；香港查 SFC 持牌人注册表</text>
    <text x="64" y="342" fill="#94a3b8" font-size="11">香港投资者赔偿基金有法定上限，并非全额兜底</text>

    <!-- Right: Rules + Scams -->
    <rect x="482" y="76" width="446" height="142" rx="12" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <text x="500" y="102" fill="#34d399" font-size="14" font-weight="700">基础交易规则（以交易所最新公告为准）</text>
    <text x="500" y="126" fill="#e2e8f0" font-size="11.5">A 股：T+1 · 100 股/手 · 9:30–11:30 / 13:00–15:00</text>
    <text x="500" y="148" fill="#cbd5e1" font-size="11.5">港股通：个人资产门槛 50 万 · T+2 交收 · 名单制标的</text>
    <text x="500" y="170" fill="#cbd5e1" font-size="11.5">港股通红利税：H 股 20% / 部分红筹 28% · 另有汇率点差</text>
    <text x="500" y="196" fill="#fbbf24" font-size="11.5" font-weight="600">算笔摩擦账：A 股 1 万元买卖来回约 15 元（≈ 0.15%）</text>

    <rect x="482" y="234" width="446" height="128" rx="12" fill="#2b1215" stroke="#ef4444" stroke-width="1.5"/>
    <text x="500" y="260" fill="#f87171" font-size="14" font-weight="700">三条防骗红线：见到即刻停手</text>
    <text x="500" y="286" fill="#fecaca" font-size="12">① 「保本高息 / 稳赚不赔」→ 收益必对应风险，先问钱借给了谁</text>
    <text x="500" y="310" fill="#fecaca" font-size="12">② 「喊单群 / 老师带单 / 代客理财」→ 不转账、不跟单、不共享屏幕</text>
    <text x="500" y="334" fill="#fecaca" font-size="12">③ 「索要验证码 / 场外配资 App」→ 验证码 = 取款密码，一律拒绝</text>

    <!-- Bottom -->
    <rect x="32" y="378" width="896" height="44" rx="10" fill="#172033" stroke="#38bdf8" stroke-width="1.3"/>
    <text x="480" y="398" text-anchor="middle" fill="#7dd3fc" font-size="12.5" font-weight="700">高频交易的隐形税：每次 1 万元来回 0.15%，每月 4 次、一年约 7.2% 摩擦成本直接吃掉复利</text>
    <text x="480" y="414" text-anchor="middle" fill="#cbd5e1" font-size="11">本页仅列规则与核验流程，不推荐任何具体机构、产品或个股；政策以监管与交易所最新规定为准</text>""",
        aria="正规账户类型、A股与港股通基础交易规则及三条防骗红线示意图",
    )

    # 6. 目标导向的三层资金架构
    svgs["l0-three-layer-capital-architecture.svg"] = svg_wrap(
        "三层资金架构：按「用钱时间」分层，而不是按「想赚多少」",
        "同样是 50 万，分层放与全仓押注，遇到 30% 回撤时是「账面波动」和「生活危机」的区别",
        """    <!-- Three Columns -->
    <rect x="32" y="76" width="286" height="286" rx="12" fill="#0d221c" stroke="#10b981" stroke-width="1.6"/>
    <text x="175" y="102" text-anchor="middle" fill="#34d399" font-size="14" font-weight="800">第一层 · 应急活钱</text>
    <text x="175" y="122" text-anchor="middle" fill="#a7f3d0" font-size="11.5">0–1 年可用 · 示例 12 万（24%）</text>
    <line x1="50" y1="136" x2="300" y2="136" stroke="#10b981" stroke-opacity="0.35"/>
    <text x="48" y="160" fill="#f8fafc" font-size="12" font-weight="700">用途</text>
    <text x="48" y="180" fill="#cbd5e1" font-size="11.5">6 个月刚性开支 + 突发医疗 / 失业</text>
    <text x="48" y="208" fill="#f8fafc" font-size="12" font-weight="700">工具</text>
    <text x="48" y="228" fill="#6ee7b7" font-size="11.5">活期 + 货币基金 + 短期逆回购</text>
    <text x="48" y="256" fill="#f8fafc" font-size="12" font-weight="700">红线</text>
    <text x="48" y="276" fill="#fca5a5" font-size="11.5">绝不买股票、权益基金或封闭产品</text>
    <rect x="48" y="296" width="254" height="48" rx="8" fill="#064e3b" fill-opacity="0.45"/>
    <text x="175" y="318" text-anchor="middle" fill="#ecfdf5" font-size="11.5" font-weight="700">目标：随时能取出，不赚高收益</text>
    <text x="175" y="336" text-anchor="middle" fill="#a7f3d0" font-size="10.5">这笔钱买的是「不被迫割肉」的权利</text>

    <rect x="337" y="76" width="286" height="286" rx="12" fill="#172033" stroke="#38bdf8" stroke-width="1.6"/>
    <text x="480" y="102" text-anchor="middle" fill="#38bdf8" font-size="14" font-weight="800">第二层 · 目标稳健钱</text>
    <text x="480" y="122" text-anchor="middle" fill="#bae6fd" font-size="11.5">1–3 年刚需 · 示例 18 万（36%）</text>
    <line x1="355" y1="136" x2="605" y2="136" stroke="#38bdf8" stroke-opacity="0.35"/>
    <text x="353" y="160" fill="#f8fafc" font-size="12" font-weight="700">用途</text>
    <text x="353" y="180" fill="#cbd5e1" font-size="11.5">买房首付、学费、大额还贷等确定支出</text>
    <text x="353" y="208" fill="#f8fafc" font-size="12" font-weight="700">工具</text>
    <text x="353" y="228" fill="#7dd3fc" font-size="11.5">存款 / 大额存单 / 短债与存单指数基金</text>
    <text x="353" y="256" fill="#f8fafc" font-size="12" font-weight="700">红线</text>
    <text x="353" y="276" fill="#fca5a5" font-size="11.5">到期日必须早于用款日，不赌反弹</text>
    <rect x="353" y="296" width="254" height="48" rx="8" fill="#172554" fill-opacity="0.45"/>
    <text x="480" y="318" text-anchor="middle" fill="#e0f2fe" font-size="11.5" font-weight="700">目标：本金稳、日期对得上</text>
    <text x="480" y="336" text-anchor="middle" fill="#93c5fd" font-size="10.5">用款日越近，波动容忍度越低</text>

    <rect x="642" y="76" width="286" height="286" rx="12" fill="#1e1b10" stroke="#fbbf24" stroke-width="1.6"/>
    <text x="785" y="102" text-anchor="middle" fill="#fbbf24" font-size="14" font-weight="800">第三层 · 长期闲钱</text>
    <text x="785" y="122" text-anchor="middle" fill="#fde68a" font-size="11.5">3–5 年+ 不动 · 示例 20 万（40%）</text>
    <line x1="660" y1="136" x2="910" y2="136" stroke="#fbbf24" stroke-opacity="0.35"/>
    <text x="658" y="160" fill="#f8fafc" font-size="12" font-weight="700">用途</text>
    <text x="658" y="180" fill="#cbd5e1" font-size="11.5">养老、长期增值，允许承受周期波动</text>
    <text x="658" y="208" fill="#f8fafc" font-size="12" font-weight="700">工具</text>
    <text x="658" y="228" fill="#fcd34d" font-size="11.5">宽基指数、债券与权益组合（L1 展开）</text>
    <text x="658" y="256" fill="#f8fafc" font-size="12" font-weight="700">红线</text>
    <text x="658" y="276" fill="#fca5a5" font-size="11.5">严禁混入消费贷、信用卡或下月房租</text>
    <rect x="658" y="296" width="254" height="48" rx="8" fill="#451a03" fill-opacity="0.45"/>
    <text x="785" y="318" text-anchor="middle" fill="#fef3c7" font-size="11.5" font-weight="700">目标：用时间换复利，年度再平衡</text>
    <text x="785" y="336" text-anchor="middle" fill="#fde68a" font-size="10.5">心态稳，靠的是期限长，不是意志力</text>

    <!-- Stress test bar -->
    <rect x="32" y="378" width="896" height="44" rx="10" fill="#2b1215" stroke="#ef4444" stroke-width="1.3"/>
    <text x="480" y="398" text-anchor="middle" fill="#fca5a5" font-size="12.5" font-weight="700">压力测试（权益跌 30%）：分层方案仅第三层亏 6 万 = 总金融资产 12%；全仓 50 万则亏 15 万 = 30% 且生活用钱被迫割肉</text>
    <text x="480" y="414" text-anchor="middle" fill="#cbd5e1" font-size="11">账户或券商只是交易通道，不会替你分层；每年把各层金额拉回目标比例即为再平衡</text>""",
        aria="三层资金架构示意图：应急活钱、目标稳健钱、长期闲钱的用途、工具、红线与30%回撤压力测试",
    )

    return svgs


def build_l1() -> dict[str, str]:
    svgs: dict[str, str] = {}

    # 7. 股票与股权的本质
    svgs["l1-equity-ownership-and-returns.svg"] = svg_wrap(
        "股票的本质：所有权份额与三条回报来源",
        "买股票 = 买公司的一小块所有权；长期回报来自企业利润再投资、分红与合理价格的回购",
        """    <!-- Left: Ownership & Return Sources -->
    <rect x="32" y="76" width="440" height="286" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="50" y="102" fill="#38bdf8" font-size="14" font-weight="700">一张营业执照的碎片：10 亿股中的 1 万股 = 万分之一</text>
    <rect x="50" y="116" width="404" height="30" rx="6" fill="#0d221c" stroke="#10b981" stroke-opacity="0.6"/>
    <text x="62" y="136" fill="#6ee7b7" font-size="12" font-weight="700">股东回报 = 利润留存再投资 + 现金分红 + 回购注销</text>

    <text x="50" y="172" fill="#f8fafc" font-size="12.5" font-weight="700">算例：股本 10 亿股 · 净利润 10 亿（EPS 1.00 元）</text>
    <rect x="50" y="184" width="404" height="56" rx="8" fill="#172033" stroke="#38bdf8" stroke-opacity="0.5"/>
    <text x="62" y="204" fill="#7dd3fc" font-size="11.5" font-weight="700">方案 A · 分红 4 亿（0.40 元/股），留存 6 亿 × 10% → 10.6 亿</text>
    <text x="62" y="226" fill="#cbd5e1" font-size="11.5">次年 EPS = 10.6 ÷ 10 = 1.06 元；现金进股东口袋</text>

    <rect x="50" y="248" width="404" height="56" rx="8" fill="#1e1b10" stroke="#fbbf24" stroke-opacity="0.6"/>
    <text x="62" y="268" fill="#fbbf24" font-size="11.5" font-weight="700">方案 B · 回购 40%：4 亿 ÷ 10 元 = 0.4 亿股注销 → 股本 9.6 亿</text>
    <text x="62" y="290" fill="#cbd5e1" font-size="11.5">次年 EPS = 10.6 ÷ 9.6 ≈ 1.10 元；公司现金同步少 4 亿</text>

    <text x="50" y="326" fill="#fca5a5" font-size="11.5" font-weight="600">判据：回购价低于内在价值才增厚股东权益，高价回购反而毁损价值</text>
    <text x="50" y="346" fill="#94a3b8" font-size="11">A 股红利税：≤1 月 20% · 1 月–1 年 10% · &gt;1 年免征</text>

    <!-- Right: Non-zero-sum vs Trading -->
    <rect x="488" y="76" width="440" height="286" rx="12" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <text x="506" y="102" fill="#34d399" font-size="14" font-weight="700">长期非零和 vs 短期负和</text>

    <rect x="506" y="118" width="404" height="88" rx="10" fill="#0d221c" stroke="#10b981" stroke-opacity="0.6"/>
    <text x="520" y="142" fill="#6ee7b7" font-size="12.5" font-weight="700">长期：所有股东整体分享企业创造的利润</text>
    <text x="520" y="164" fill="#cbd5e1" font-size="11.5">利润留存再投资带来增量，分红与回购返还现金</text>
    <text x="520" y="188" fill="#94a3b8" font-size="11">企业持续赚钱 → 不需要有人「输」才能有人「赢」</text>

    <rect x="506" y="218" width="404" height="88" rx="10" fill="#2b1215" stroke="#ef4444" stroke-opacity="0.6"/>
    <text x="520" y="242" fill="#fca5a5" font-size="12.5" font-weight="700">短期：频繁互搏还要持续扣掉交易摩擦</text>
    <text x="520" y="264" fill="#e2e8f0" font-size="11.5">1 万元买卖来回约 15 元（≈ 0.15%，见 L0 第 5 课）</text>
    <text x="520" y="288" fill="#fbbf24" font-size="11.5" font-weight="600">每月 4 次 → 一年约 7.2% 摩擦成本直接吃掉复利</text>

    <text x="506" y="330" fill="#cbd5e1" font-size="11.5">港股通红利税：H 股 20% / 部分红筹 28%</text>
    <text x="506" y="348" fill="#94a3b8" font-size="11">订单簿撮合与边际定价留待 L2 关卡课展开</text>

    <!-- Bottom takeaway -->
    <rect x="32" y="378" width="896" height="44" rx="10" fill="#172033" stroke="#38bdf8" stroke-width="1.3"/>
    <text x="480" y="398" text-anchor="middle" fill="#7dd3fc" font-size="12.5" font-weight="700">短期价格是情绪与资金的报价，长期回报是所有权创造的现金流；股权只进 L0 第三层长期闲钱</text>
    <text x="480" y="414" text-anchor="middle" fill="#cbd5e1" font-size="11">教育内容，不构成投资建议；以上为教学示例数字，请代入自己的真实账单与规则</text>""",
        aria="股票所有权与回报来源示意图，展示分红40%与回购40%对EPS的影响，以及长期非零和与短期交易摩擦对比",
    )

    # 8. 基金与指数入门
    svgs["l1-funds-and-index-basics.svg"] = svg_wrap(
        "基金与指数入门：选对类别、算清费率、认清交易机制",
        "宽基靠自动新陈代谢与低成本胜出；每年 1 个百分点的费率差，20 年复利可差出约 6.62 万元",
        """    <!-- Three Index Species -->
    <rect x="32" y="76" width="286" height="166" rx="12" fill="#0d221c" stroke="#10b981" stroke-width="1.5"/>
    <text x="175" y="102" text-anchor="middle" fill="#34d399" font-size="13.5" font-weight="800">宽基指数 · 核心仓</text>
    <text x="48" y="128" fill="#cbd5e1" font-size="11.5">按规则覆盖全市场</text>
    <text x="48" y="150" fill="#cbd5e1" font-size="11.5">定期调样：淘汰衰落公司</text>
    <text x="48" y="172" fill="#cbd5e1" font-size="11.5">自动纳入新晋龙头</text>
    <text x="48" y="202" fill="#6ee7b7" font-size="11.5" font-weight="700">低费率 + 分散单一公司风险</text>
    <text x="48" y="226" fill="#94a3b8" font-size="10.5">沪深300 / 中证A500 / 标普500 等</text>

    <rect x="337" y="76" width="286" height="166" rx="12" fill="#172033" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="480" y="102" text-anchor="middle" fill="#38bdf8" font-size="13.5" font-weight="800">红利 / 策略 · 风格仓</text>
    <text x="353" y="128" fill="#cbd5e1" font-size="11.5">按股息率、分红稳定性筛选</text>
    <text x="353" y="150" fill="#cbd5e1" font-size="11.5">偏现金流与低波动风格</text>
    <text x="353" y="182" fill="#fca5a5" font-size="11.5" font-weight="700">误判：把高股息当保本</text>
    <text x="353" y="204" fill="#cbd5e1" font-size="11">盈利下滑时分红同样会砍</text>
    <text x="353" y="226" fill="#94a3b8" font-size="10.5">需扣港股通 20% / 28% 红利税</text>

    <rect x="642" y="76" width="286" height="166" rx="12" fill="#1e1b10" stroke="#fbbf24" stroke-width="1.5"/>
    <text x="785" y="102" text-anchor="middle" fill="#fbbf24" font-size="13.5" font-weight="800">行业 / 主题 · 卫星仓</text>
    <text x="658" y="128" fill="#cbd5e1" font-size="11.5">限定单一赛道，集中度高</text>
    <text x="658" y="150" fill="#cbd5e1" font-size="11.5">用于表达特定行业判断</text>
    <text x="658" y="182" fill="#fca5a5" font-size="11.5" font-weight="700">误判：景气顶峰追新发产品</text>
    <text x="658" y="204" fill="#cbd5e1" font-size="11">批量发行常是情绪高点信号</text>
    <text x="658" y="226" fill="#94a3b8" font-size="10.5">仓位应严格小于宽基核心仓</text>

    <!-- Fee drag -->
    <rect x="32" y="256" width="510" height="106" rx="12" fill="#0f172a" stroke="#ef4444" stroke-width="1.4"/>
    <text x="50" y="280" fill="#f87171" font-size="13" font-weight="700">费率复利账：10 万本金 · 毛年化 6%（假设）· 20 年</text>
    <text x="50" y="304" fill="#cbd5e1" font-size="11.5">综合费率 0.20%（宽基 ETF）</text>
    <rect x="256" y="292" width="160" height="16" rx="4" fill="#10b981"/>
    <text x="426" y="305" fill="#6ee7b7" font-size="11.5" font-weight="700">30.81 万</text>
    <text x="50" y="328" fill="#cbd5e1" font-size="11.5">综合费率 0.60%（场外指数）</text>
    <rect x="256" y="316" width="146" height="16" rx="4" fill="#38bdf8"/>
    <text x="412" y="329" fill="#7dd3fc" font-size="11.5" font-weight="700">28.43 万</text>
    <text x="50" y="352" fill="#cbd5e1" font-size="11.5">综合费率 1.40%（主动权益）</text>
    <rect x="256" y="340" width="124" height="16" rx="4" fill="#f59e0b"/>
    <text x="390" y="353" fill="#fbbf24" font-size="11.5" font-weight="700">24.19 万（少 6.62 万）</text>

    <!-- On-exchange vs OTC -->
    <rect x="558" y="256" width="370" height="106" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.4"/>
    <text x="576" y="280" fill="#38bdf8" font-size="13" font-weight="700">场内 ETF vs 场外基金</text>
    <text x="576" y="302" fill="#e2e8f0" font-size="11.5">场内：实时撮合价 · A 股股票 ETF 多为 T+1</text>
    <text x="576" y="324" fill="#fca5a5" font-size="11.5" font-weight="700">溢价坑：净值 1.000 买入 1.020，回归亏 1.96%</text>
    <text x="576" y="346" fill="#cbd5e1" font-size="11.5">场外：按收盘净值确认 · 15:00 后顺延下一日</text>

    <!-- Bottom -->
    <rect x="32" y="378" width="896" height="44" rx="10" fill="#1e1b10" stroke="#f59e0b" stroke-width="1.3"/>
    <text x="480" y="398" text-anchor="middle" fill="#fbbf24" font-size="12.5" font-weight="700">费率确定、超额不确定：新手先用低费率宽基 + 定投跑通纪律，权益基金只进 L0 第三层</text>
    <text x="480" y="414" text-anchor="middle" fill="#cbd5e1" font-size="11">跨境 QDII 除溢价外还需注意额度、确认与赎回到账更慢；不构成具体产品推荐</text>""",
        aria="基金与指数入门示意图：宽基红利主题三类指数、10万本金20年费率差算例与场内场外机制对比",
    )

    # 9. 债券与固收入门
    svgs["l1-bonds-and-fixed-income.svg"] = svg_wrap(
        "债券与固收入门：一张借条、一条利率反向律、一个久期直觉",
        "面值 100 元、票息 3%、3 年期：市场利率每升 1 个百分点，价格约跌 2.8%（修正久期约 2.83 年）",
        """    <!-- Left: Bond Cash Flows -->
    <rect x="32" y="76" width="410" height="286" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="50" y="102" fill="#38bdf8" font-size="14" font-weight="700">借条四要素：面值 100 · 票息 3% · 3 年到期</text>
    <rect x="50" y="116" width="374" height="30" rx="6" fill="#0d221c" stroke="#10b981" stroke-opacity="0.6"/>
    <text x="62" y="136" fill="#6ee7b7" font-size="12" font-weight="700">价格 = 3/(1+y) + 3/(1+y)² + 103/(1+y)³</text>

    <text x="50" y="172" fill="#f8fafc" font-size="12" font-weight="700">合同现金流（与市场利率无关）</text>
    <rect x="50" y="184" width="104" height="44" rx="6" fill="#172033" stroke="#38bdf8" stroke-opacity="0.6"/>
    <text x="102" y="203" text-anchor="middle" fill="#7dd3fc" font-size="11" font-weight="700">第 1 年</text>
    <text x="102" y="220" text-anchor="middle" fill="#e2e8f0" font-size="12">+3 元</text>
    <rect x="164" y="184" width="104" height="44" rx="6" fill="#172033" stroke="#38bdf8" stroke-opacity="0.6"/>
    <text x="216" y="203" text-anchor="middle" fill="#7dd3fc" font-size="11" font-weight="700">第 2 年</text>
    <text x="216" y="220" text-anchor="middle" fill="#e2e8f0" font-size="12">+3 元</text>
    <rect x="278" y="184" width="146" height="44" rx="6" fill="#0d221c" stroke="#10b981" stroke-opacity="0.7"/>
    <text x="351" y="203" text-anchor="middle" fill="#6ee7b7" font-size="11" font-weight="700">第 3 年</text>
    <text x="351" y="220" text-anchor="middle" fill="#ecfdf5" font-size="12" font-weight="700">+103 元（本息）</text>

    <rect x="50" y="244" width="374" height="102" rx="8" fill="#1e1b10" stroke="#fbbf24" stroke-opacity="0.6"/>
    <text x="64" y="268" fill="#fbbf24" font-size="12" font-weight="700">票息固定 ≠ 收益固定：真正随行情变的是到期收益率 YTM</text>
    <text x="64" y="292" fill="#e2e8f0" font-size="11.5">新债给 4% 时，旧债 3% 必须降价卖，买家才肯接</text>
    <text x="64" y="314" fill="#cbd5e1" font-size="11.5">利率涨 → 旧债价格跌；利率跌 → 旧债价格涨</text>
    <text x="64" y="334" fill="#94a3b8" font-size="11">票面利率是合同价，YTM 才是按市价买入的年化回报</text>

    <!-- Right: Price table + duration -->
    <rect x="458" y="76" width="470" height="286" rx="12" fill="#0f172a" stroke="#ef4444" stroke-width="1.5"/>
    <text x="476" y="102" fill="#f87171" font-size="14" font-weight="700">市场收益率 y → 债券价格（久期约 2.83 年）</text>
    <text x="476" y="130" fill="#cbd5e1" font-size="12">y = 2%（低于票息）</text>
    <rect x="660" y="117" width="104" height="18" rx="4" fill="#10b981" fill-opacity="0.75"/>
    <text x="774" y="131" fill="#6ee7b7" font-size="12" font-weight="700">102.88 元（溢价）</text>
    <text x="476" y="164" fill="#f8fafc" font-size="12" font-weight="700">y = 3%（等于票息）</text>
    <rect x="660" y="151" width="94" height="18" rx="4" fill="#38bdf8" fill-opacity="0.75"/>
    <text x="764" y="165" fill="#7dd3fc" font-size="12" font-weight="700">100.00 元（平价）</text>
    <text x="476" y="198" fill="#cbd5e1" font-size="12">y = 4%（高于票息）</text>
    <rect x="660" y="185" width="84" height="18" rx="4" fill="#f59e0b" fill-opacity="0.8"/>
    <text x="754" y="199" fill="#fbbf24" font-size="12" font-weight="700">97.22 元（−2.78%）</text>
    <text x="476" y="232" fill="#cbd5e1" font-size="12">y = 5%（再升 1pct）</text>
    <rect x="660" y="219" width="74" height="18" rx="4" fill="#ef4444" fill-opacity="0.8"/>
    <text x="744" y="233" fill="#fca5a5" font-size="12" font-weight="700">94.55 元（−5.45%）</text>

    <rect x="476" y="254" width="434" height="92" rx="8" fill="#172033" stroke="#38bdf8" stroke-opacity="0.6"/>
    <text x="490" y="278" fill="#7dd3fc" font-size="12" font-weight="700">久期直觉：价格变动% ≈ −修正久期 × 利率变动</text>
    <text x="490" y="300" fill="#e2e8f0" font-size="11.5">3 年期：−2.83 × 1% ≈ −2.83%；10 年期常约 −8% 至 −9%</text>
    <line x1="490" y1="312" x2="896" y2="312" stroke="#334155"/>
    <text x="490" y="332" fill="#cbd5e1" font-size="11.5">利率债怕加息与通胀；信用债另怕违约与利差走阔</text>

    <!-- Bottom -->
    <rect x="32" y="378" width="896" height="44" rx="10" fill="#2b1215" stroke="#ef4444" stroke-width="1.3"/>
    <text x="480" y="398" text-anchor="middle" fill="#fca5a5" font-size="12.5" font-weight="700">固收 ≠ 保本：银行理财已净值化，纯债基金也会回撤；第二层资金要匹配到期日而非赌利率方向</text>
    <text x="480" y="414" text-anchor="middle" fill="#cbd5e1" font-size="11">央行资产负债表与 H.4.1 等流动性机制留待 L3；以上为教学示例，不构成产品推荐</text>""",
        aria="债券与固收入门示意图：3年期3%票息债券现金流、市场收益率2%至5%对应价格与久期敏感度",
    )

    # 10. 定投与再平衡
    rebalance_span = 334
    before_stock = round(rebalance_span * 7.8 / 11.8)  # 221 px = 66.1%
    before_bond = rebalance_span - before_stock        # 113 px = 33.9%
    after_stock = round(rebalance_span * 0.60)         # 200 px = 60.0%
    after_bond = rebalance_span - after_stock          # 134 px = 40.0%
    svgs["l1-dca-and-rebalancing.svg"] = svg_wrap(
        "定投与再平衡：跌时多买份额，涨回目标比例",
        "10 期各投 1,000 元共买 1,350 份、平均成本约 7.41 元；但标的若一直不涨，定投照样亏钱",
        f"""    <!-- Left: DCA Backtest -->
    <rect x="32" y="76" width="510" height="286" rx="12" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <text x="50" y="102" fill="#34d399" font-size="14" font-weight="700">历史情景回测（教学简化）：10 期 × 1,000 元</text>
    <text x="50" y="122" fill="#94a3b8" font-size="11">价格路径：10 → 8 → 6 → 5 → 5 → 6 → 8 → 10 → 12 → 12 元</text>

    <!-- Share bars -->
    <text x="50" y="152" fill="#cbd5e1" font-size="11">5 元时买 200 份</text>
    <rect x="166" y="139" width="180" height="17" rx="4" fill="#10b981"/>
    <text x="356" y="152" fill="#6ee7b7" font-size="11" font-weight="700">低价多买</text>
    <text x="50" y="180" fill="#cbd5e1" font-size="11">10 元时买 100 份</text>
    <rect x="166" y="167" width="90" height="17" rx="4" fill="#38bdf8"/>
    <text x="266" y="180" fill="#7dd3fc" font-size="11" font-weight="700">中价适中</text>
    <text x="50" y="208" fill="#cbd5e1" font-size="11">12 元时买 83 份</text>
    <rect x="166" y="195" width="75" height="17" rx="4" fill="#f59e0b"/>
    <text x="251" y="208" fill="#fbbf24" font-size="11" font-weight="700">高价少买</text>

    <rect x="50" y="222" width="474" height="62" rx="8" fill="#0d221c" stroke="#10b981" stroke-opacity="0.6"/>
    <text x="64" y="244" fill="#6ee7b7" font-size="12" font-weight="700">累计 1,350 份 · 平均成本 = 10,000 ÷ 1,350 ≈ 7.41 元/份</text>
    <text x="64" y="266" fill="#cbd5e1" font-size="11.5">期末 12 元 → 16,200 元（+62%）；一次性买 1,000 份 → 12,000 元（+20%）</text>

    <rect x="50" y="294" width="474" height="52" rx="8" fill="#2b1215" stroke="#ef4444" stroke-opacity="0.6"/>
    <text x="64" y="316" fill="#fca5a5" font-size="11.5" font-weight="700">反面算例：若期末仍是 5 元 → 1,350 × 5 = 6,750 元（−32.5%）</text>
    <text x="64" y="336" fill="#cbd5e1" font-size="11">定投平滑买点，不消除标的本身下跌的风险；单边上涨时一次性投入通常更好</text>

    <!-- Right: Rebalancing -->
    <rect x="558" y="76" width="370" height="286" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="576" y="102" fill="#38bdf8" font-size="14" font-weight="700">再平衡：60% 股 + 40% 债</text>
    <text x="576" y="124" fill="#94a3b8" font-size="11">初始 10 万（股 6 万 / 债 4 万），股涨 30%、债持平</text>

    <text x="576" y="156" fill="#f8fafc" font-size="12" font-weight="700">调整前（总 11.80 万）</text>
    <rect x="576" y="166" width="{before_stock}" height="20" rx="4" fill="#fbbf24" fill-opacity="0.85"/>
    <rect x="{576 + before_stock}" y="166" width="{before_bond}" height="20" rx="4" fill="#38bdf8" fill-opacity="0.7"/>
    <text x="{576 + before_stock // 2}" y="180" text-anchor="middle" fill="#1e1b10" font-size="11" font-weight="700">股 7.80 万（66.1%）</text>
    <text x="{576 + before_stock + before_bond // 2}" y="180" text-anchor="middle" fill="#0b1120" font-size="11" font-weight="700">债 4.00 万</text>

    <text x="576" y="216" fill="#fbbf24" font-size="11.5" font-weight="700">偏离 +6.1pct → 卖 0.72 万股票买入债券</text>
    <text x="576" y="246" fill="#f8fafc" font-size="12" font-weight="700">调整后（总 11.80 万，不增减本金）</text>
    <rect x="576" y="256" width="{after_stock}" height="20" rx="4" fill="#fbbf24" fill-opacity="0.85"/>
    <rect x="{576 + after_stock}" y="256" width="{after_bond}" height="20" rx="4" fill="#38bdf8" fill-opacity="0.7"/>
    <text x="{576 + after_stock // 2}" y="270" text-anchor="middle" fill="#1e1b10" font-size="11" font-weight="700">股 7.08 万（60%）</text>
    <text x="{576 + after_stock + after_bond // 2}" y="270" text-anchor="middle" fill="#0b1120" font-size="11" font-weight="700">债 4.72 万（40%）</text>

    <rect x="576" y="294" width="334" height="52" rx="8" fill="#172033" stroke="#38bdf8" stroke-opacity="0.6"/>
    <text x="590" y="316" fill="#7dd3fc" font-size="11.5" font-weight="700">规则：每年固定日期或偏离 ±5 个百分点</text>
    <text x="590" y="336" fill="#cbd5e1" font-size="11">优先用新增结余补低估资产，少卖少付摩擦</text>

    <!-- Bottom -->
    <rect x="32" y="378" width="896" height="44" rx="10" fill="#1e1b10" stroke="#f59e0b" stroke-width="1.3"/>
    <text x="480" y="398" text-anchor="middle" fill="#fbbf24" font-size="12.5" font-weight="700">三个前提缺一不可：第三层长期闲钱 + 现金流不中断 + 标的长期有价值；否则只是更均匀地亏损</text>
    <text x="480" y="414" text-anchor="middle" fill="#cbd5e1" font-size="11">场外基金按收盘净值确认、非交易日顺延；场内 ETF 留意 1 手门槛与盘中溢价</text>""",
        aria="定投与再平衡示意图：10期定投份额柱状、平均成本7.41元与期末5元仍亏32.5%的反面算例，以及60/40股债再平衡",
    )

    # 11. 年报速读入门
    svgs["l1-annual-report-five-numbers.svg"] = svg_wrap(
        "年报速读五个数：先证伪，再谈亮点",
        "营业收入 · 扣非净利润 · 经营现金流 · 资产负债率 · ROE：五分钟看出利润有没有变成真金白银",
        """    <!-- Five-number table -->
    <rect x="32" y="76" width="560" height="286" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="50" y="102" fill="#38bdf8" font-size="14" font-weight="700">虚构「示例制造」两年对照（教学示例）</text>
    <rect x="50" y="114" width="524" height="26" rx="5" fill="#172033"/>
    <text x="62" y="132" fill="#7dd3fc" font-size="11.5" font-weight="700">五个数</text>
    <text x="290" y="132" text-anchor="middle" fill="#e2e8f0" font-size="11.5" font-weight="700">2024 年</text>
    <text x="420" y="132" text-anchor="middle" fill="#e2e8f0" font-size="11.5" font-weight="700">2025 年</text>
    <text x="562" y="132" text-anchor="end" fill="#fbbf24" font-size="11.5" font-weight="700">读法</text>

    <text x="62" y="166" fill="#f8fafc" font-size="11.5">① 营业收入</text>
    <text x="290" y="166" text-anchor="middle" fill="#cbd5e1" font-size="11.5">100 亿</text>
    <text x="420" y="166" text-anchor="middle" fill="#6ee7b7" font-size="11.5">110 亿</text>
    <text x="562" y="166" text-anchor="end" fill="#6ee7b7" font-size="11">+10.0%</text>
    <line x1="50" y1="178" x2="574" y2="178" stroke="#334155"/>

    <text x="62" y="200" fill="#f8fafc" font-size="11.5">② 扣非归母净利润</text>
    <text x="290" y="200" text-anchor="middle" fill="#cbd5e1" font-size="11.5">8 亿</text>
    <text x="420" y="200" text-anchor="middle" fill="#6ee7b7" font-size="11.5">9 亿</text>
    <text x="562" y="200" text-anchor="end" fill="#6ee7b7" font-size="11">+12.5%</text>
    <line x1="50" y1="212" x2="574" y2="212" stroke="#334155"/>

    <text x="62" y="234" fill="#f8fafc" font-size="11.5" font-weight="700">③ 经营活动现金流净额</text>
    <text x="290" y="234" text-anchor="middle" fill="#cbd5e1" font-size="11.5">9 亿</text>
    <text x="420" y="234" text-anchor="middle" fill="#fca5a5" font-size="11.5" font-weight="700">4 亿</text>
    <text x="562" y="234" text-anchor="end" fill="#fca5a5" font-size="11">−55.6%</text>
    <line x1="50" y1="246" x2="574" y2="246" stroke="#334155"/>

    <text x="62" y="268" fill="#f8fafc" font-size="11.5">④ 资产负债率</text>
    <text x="290" y="268" text-anchor="middle" fill="#cbd5e1" font-size="11.5">45%</text>
    <text x="420" y="268" text-anchor="middle" fill="#fca5a5" font-size="11.5" font-weight="700">62%</text>
    <text x="562" y="268" text-anchor="end" fill="#fca5a5" font-size="11">+17pct</text>
    <line x1="50" y1="280" x2="574" y2="280" stroke="#334155"/>

    <text x="62" y="302" fill="#f8fafc" font-size="11.5">⑤ ROE</text>
    <text x="290" y="302" text-anchor="middle" fill="#cbd5e1" font-size="11.5">12%</text>
    <text x="420" y="302" text-anchor="middle" fill="#fca5a5" font-size="11.5">10%</text>
    <text x="562" y="302" text-anchor="end" fill="#fca5a5" font-size="11">−2pct</text>

    <rect x="50" y="316" width="524" height="34" rx="6" fill="#2b1215" stroke="#ef4444" stroke-opacity="0.6"/>
    <text x="312" y="337" text-anchor="middle" fill="#fca5a5" font-size="11.5" font-weight="700">利润在涨、现金却腰斩 → 先停下查应收账款与存货，不急着下结论</text>

    <!-- Right: Cross-check -->
    <rect x="608" y="76" width="320" height="286" rx="12" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <text x="626" y="102" fill="#34d399" font-size="14" font-weight="700">交叉验证：净现比</text>
    <rect x="626" y="116" width="284" height="30" rx="6" fill="#0d221c" stroke="#10b981" stroke-opacity="0.6"/>
    <text x="768" y="136" text-anchor="middle" fill="#6ee7b7" font-size="11.5" font-weight="700">经营现金流 ÷ 扣非净利润</text>

    <text x="626" y="174" fill="#f8fafc" font-size="12" font-weight="700">2024 年</text>
    <text x="626" y="200" fill="#6ee7b7" font-size="16" font-weight="800">9 ÷ 8 = 1.13</text>
    <text x="626" y="220" fill="#cbd5e1" font-size="11">制造/消费业经验参考线 ≈ 1.13</text>
    <line x1="626" y1="234" x2="910" y2="234" stroke="#334155"/>

    <text x="626" y="258" fill="#f8fafc" font-size="12" font-weight="700">2025 年</text>
    <text x="626" y="284" fill="#f87171" font-size="16" font-weight="800">4 ÷ 9 ≈ 0.44</text>
    <text x="626" y="304" fill="#fca5a5" font-size="11">每记 1 元利润只收回约 0.44 元现金</text>
    <text x="626" y="336" fill="#fbbf24" font-size="11" font-weight="600">升级：八大科目排雷 + 审计意见核查</text>

    <!-- Bottom -->
    <rect x="32" y="378" width="896" height="44" rx="10" fill="#172033" stroke="#38bdf8" stroke-width="1.3"/>
    <text x="480" y="398" text-anchor="middle" fill="#7dd3fc" font-size="12.5" font-weight="700">五个数是筛查器不是判决书：银行/保险/地产口径不同；至少连看 3–5 年，并与去年承诺交叉对照</text>
    <text x="480" y="414" text-anchor="middle" fill="#cbd5e1" font-size="11">A 股年报次年 4 月底前披露、巨潮资讯网为法定平台；港股按 HKFRS/IFRS 口径需自行剔一次性项目</text>""",
        aria="年报速读五个数示意图：示例制造2024与2025两年营收、扣非净利、经营现金流、资产负债率、ROE对照及净现比1.13降至0.44",
    )

    # 12. 估值入门与低PE陷阱
    svgs["l1-valuation-and-low-pe-trap.svg"] = svg_wrap(
        "估值三尺子与周期顶峰「低 PE」陷阱",
        "PE = 市值 ÷ 净利润 · PB = 市值 ÷ 净资产 · 股息率 = 每股分红 ÷ 股价；分母虚高时，最低的 PE 反而是最贵的时刻",
        """    <!-- Left: Three Tools -->
    <rect x="32" y="76" width="330" height="286" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="48" y="102" fill="#38bdf8" font-size="14" font-weight="700">三把入门尺子</text>

    <rect x="48" y="116" width="298" height="62" rx="8" fill="#172033" stroke="#38bdf8" stroke-opacity="0.6"/>
    <text x="60" y="138" fill="#7dd3fc" font-size="12" font-weight="700">PE = 市值 ÷ 净利润 = 股价 ÷ EPS</text>
    <text x="60" y="160" fill="#cbd5e1" font-size="11">先问：分母是扣非吗？顶峰利润可持续吗？</text>

    <rect x="48" y="188" width="298" height="62" rx="8" fill="#0d221c" stroke="#10b981" stroke-opacity="0.6"/>
    <text x="60" y="210" fill="#6ee7b7" font-size="12" font-weight="700">PB = 市值 ÷ 归母净资产</text>
    <text x="60" y="232" fill="#cbd5e1" font-size="11">破净不必便宜：ROE 低会合理化折价</text>

    <rect x="48" y="260" width="298" height="86" rx="8" fill="#1e1b10" stroke="#fbbf24" stroke-opacity="0.6"/>
    <text x="60" y="282" fill="#fbbf24" font-size="12" font-weight="700">股息率 = 每股分红 ÷ 股价</text>
    <text x="60" y="304" fill="#cbd5e1" font-size="11">股价腰斩会让股息率「自动翻倍」</text>
    <line x1="60" y1="314" x2="334" y2="314" stroke="#334155"/>
    <text x="60" y="334" fill="#fca5a5" font-size="11" font-weight="600">港股通税后：5% 名义 → H 股 4.0% / 红筹 3.6%</text>

    <!-- Right: Cyclical Trap -->
    <rect x="378" y="76" width="550" height="286" rx="12" fill="#0f172a" stroke="#ef4444" stroke-width="1.5"/>
    <text x="396" y="102" fill="#f87171" font-size="14" font-weight="700">周期股算例：股本 10 亿股 · 股价 10 元 → 市值 100 亿</text>

    <rect x="396" y="116" width="514" height="54" rx="8" fill="#172033" stroke="#38bdf8" stroke-opacity="0.6"/>
    <text x="410" y="138" fill="#7dd3fc" font-size="12" font-weight="700">阶段 1 · 周期低谷：净利 5 亿 / EPS 0.50 元 → PE = 20.0x</text>
    <text x="410" y="158" fill="#cbd5e1" font-size="11">表面「太贵」；此时盈利被压缩，分母小</text>

    <rect x="396" y="180" width="514" height="54" rx="8" fill="#2b1215" stroke="#ef4444" stroke-opacity="0.8"/>
    <text x="410" y="202" fill="#fca5a5" font-size="12" font-weight="800">阶段 2 · 景气顶峰：净利 25 亿 / EPS 2.50 元 → PE = 4.0x</text>
    <text x="410" y="222" fill="#fecaca" font-size="11">表面「才 4 倍真便宜」；但 25 亿利润不可持续</text>

    <rect x="396" y="244" width="514" height="102" rx="8" fill="#0d221c" stroke="#10b981" stroke-opacity="0.6"/>
    <text x="410" y="268" fill="#6ee7b7" font-size="12" font-weight="700">阶段 3 · 盈利回落至 5 亿（EPS 0.50 元）</text>
    <text x="410" y="290" fill="#e2e8f0" font-size="11.5">若股价仍 10 元 → PE 又变 20.0x；若市场给 10x → 股价 5 元（−50%）</text>
    <text x="410" y="314" fill="#fbbf24" font-size="11.5" font-weight="600">周期股常是「高 PE 买、低 PE 卖」，与直觉正好相反</text>
    <text x="410" y="334" fill="#94a3b8" font-size="11">先用 L1 第 5 课五个数验利润质量，再用倍数问「分母可信吗」</text>

    <!-- Bottom -->
    <rect x="32" y="378" width="896" height="44" rx="10" fill="#172033" stroke="#38bdf8" stroke-width="1.3"/>
    <text x="480" y="398" text-anchor="middle" fill="#7dd3fc" font-size="12.5" font-weight="700">相对估值只是第一道筛子：低 PE / 低 PB / 高股息率是线索而非买点，反向估值与绝对定价留待 L2</text>
    <text x="480" y="414" text-anchor="middle" fill="#cbd5e1" font-size="11">A 股注意静态 / TTM / 动态口径差异；港股通红利税 H 股 20%、部分红筹 28% 需先扣税再比</text>""",
        aria="估值入门与低PE陷阱示意图：PE、PB、股息率公式与周期股低谷20倍、顶峰4倍、回落腰斩的三阶段算例",
    )

    # 13. 第一份完整投资决策
    svgs["l1-first-investment-decision.svg"] = svg_wrap(
        "第一份完整投资决策：六步流水线与「暂缓」也是答案",
        "先分层、再验数、后估值、终定仓位与退出；允许结论是不买，写不清证伪红线就暂缓",
        """    <!-- Six-step Pipeline -->
    <rect x="32" y="76" width="545" height="286" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="50" y="102" fill="#38bdf8" font-size="14" font-weight="700">六步决策流水线（顺序不可倒置）</text>

    <rect x="50" y="116" width="509" height="34" rx="6" fill="#0d221c" stroke="#10b981" stroke-opacity="0.6"/>
    <text x="62" y="138" fill="#6ee7b7" font-size="11.5" font-weight="700">1 · 资金归属：只用 L0 第三层长期闲钱；第一、二层钱直接停止</text>
    <rect x="50" y="156" width="509" height="34" rx="6" fill="#172033" stroke="#38bdf8" stroke-opacity="0.6"/>
    <text x="62" y="178" fill="#7dd3fc" font-size="11.5" font-weight="700">2 · 标的定性：宽基 / 债券 / 个股所有权，讲不清靠什么赚钱就暂缓</text>
    <rect x="50" y="196" width="509" height="34" rx="6" fill="#172033" stroke="#38bdf8" stroke-opacity="0.6"/>
    <text x="62" y="218" fill="#7dd3fc" font-size="11.5" font-weight="700">3 · 五数速读：营收 / 扣非 / 经营现金流 / 资产负债率 / ROE</text>
    <rect x="50" y="236" width="509" height="34" rx="6" fill="#172033" stroke="#38bdf8" stroke-opacity="0.6"/>
    <text x="62" y="258" fill="#7dd3fc" font-size="11.5" font-weight="700">4 · 估值三尺子：PE / PB / 股息率，先问分母是否可持续</text>
    <rect x="50" y="276" width="509" height="34" rx="6" fill="#1e1b10" stroke="#fbbf24" stroke-opacity="0.6"/>
    <text x="62" y="298" fill="#fbbf24" font-size="11.5" font-weight="700">5 · 工具核验：六合一计算器（redflag / dcf / position / hk …）</text>
    <rect x="50" y="316" width="509" height="34" rx="6" fill="#2b1215" stroke="#ef4444" stroke-opacity="0.6"/>
    <text x="62" y="338" fill="#fca5a5" font-size="11.5" font-weight="700">6 · 仓位与退出：核心假设卡片 + 证伪红线 + 退出计划</text>

    <!-- Right: Case + Stress -->
    <rect x="593" y="76" width="335" height="164" rx="12" fill="#0f172a" stroke="#f59e0b" stroke-width="1.5"/>
    <text x="611" y="102" fill="#fbbf24" font-size="13.5" font-weight="800">示例结论：暂缓 / 不买</text>
    <text x="611" y="126" fill="#e2e8f0" font-size="11.5">承接 L1 第 5 课「示例制造」2025 年：</text>
    <text x="611" y="148" fill="#cbd5e1" font-size="11.5">净现比 4 ÷ 9 ≈ 0.44（2024 年 1.13）</text>
    <text x="611" y="170" fill="#cbd5e1" font-size="11.5">负债率 62% · ROE 10% · PE 4.0x</text>
    <line x1="611" y1="182" x2="910" y2="182" stroke="#334155"/>
    <text x="611" y="204" fill="#fca5a5" font-size="11.5" font-weight="700">第 3 步财务质量未过 + 低 PE 陷阱形态</text>
    <text x="611" y="226" fill="#94a3b8" font-size="11">仓位能扛住亏损 ≠ 逻辑值得下注</text>

    <rect x="593" y="254" width="335" height="108" rx="12" fill="#0d221c" stroke="#10b981" stroke-width="1.5"/>
    <text x="611" y="278" fill="#34d399" font-size="13" font-weight="700">仓位与压力测试（50 万金融资产）</text>
    <text x="611" y="300" fill="#cbd5e1" font-size="11.5">第三层 20 万中取 2 万 = 总金融资产 4%</text>
    <text x="611" y="322" fill="#cbd5e1" font-size="11.5">跌 30% → 亏 6,000 元 = 总金融资产 1.2%</text>
    <text x="611" y="344" fill="#6ee7b7" font-size="11" font-weight="600">≥3% 仓位按模板铁律必填核心假设监控卡片</text>

    <!-- Bottom -->
    <rect x="32" y="378" width="896" height="44" rx="10" fill="#172033" stroke="#38bdf8" stroke-width="1.3"/>
    <text x="480" y="398" text-anchor="middle" fill="#7dd3fc" font-size="12.5" font-weight="700">决策必须落成一张可复核的纸：三层归属 + 五个数 + 三尺子 + 计算器 + 3 条证伪红线 + 退出计划</text>
    <text x="480" y="414" text-anchor="middle" fill="#cbd5e1" font-size="11">配套《股票核心假设监控卡片》模板；下一课进入 L2 股票涨跌的底层原理</text>""",
        aria="第一份完整投资决策示意图：六步决策流水线、示例制造暂缓结论与2万元仓位跌30%亏6000元占总资产1.2%的压力测试",
    )

    return svgs


BUILDERS = {"L0": build_l0, "L1": build_l1}


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate curriculum infographic SVGs")
    parser.add_argument(
        "--stage",
        choices=("L0", "L1", "all"),
        default="all",
        help="Stage whose SVGs to generate",
    )
    args = parser.parse_args()
    stages = list(BUILDERS) if args.stage == "all" else [args.stage]
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    generated = 0
    for stage in stages:
        builder = BUILDERS.get(stage)
        if builder is None:
            print(f"No curriculum diagrams registered for stage {stage} yet.")
            continue
        svgs = builder()
        for name, content in svgs.items():
            (OUT_DIR / name).write_text(content, encoding="utf-8")
            generated += 1
    print(f"Generated {generated} SVGs in {OUT_DIR} (stage={args.stage})")


if __name__ == "__main__":
    main()
