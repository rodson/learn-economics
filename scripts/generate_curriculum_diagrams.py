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


BUILDERS = {"L0": build_l0}


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate curriculum infographic SVGs")
    parser.add_argument(
        "--stage",
        choices=("L0", "L1", "all"),
        default="all",
        help="Stage whose SVGs to generate (L1 becomes available in a later task)",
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
