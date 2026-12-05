#!/usr/bin/env python3
"""Generate consistent, high-contrast dark-theme SVG infographics for Learn Economics docs.

Zero external dependencies (Python 3 stdlib only). Outputs crisp vector SVGs into
`docs/assets/diagrams/` matching the VitePress dark/light documentation aesthetic.
"""

from __future__ import annotations

import math
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "docs/assets/diagrams"

FONT = "-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei','Segoe UI',sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace"


def svg_wrap(title: str, subtitle: str, body: str, width: int = 960, height: int = 440, aria: str = "") -> str:
    aria_label = escape(aria or title)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{aria_label}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0b1120"/>
      <stop offset="100%" stop-color="#111827"/>
    </linearGradient>
    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#64748b"/>
    </marker>
    <marker id="arrow-green" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#10b981"/>
    </marker>
    <marker id="arrow-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#ef4444"/>
    </marker>
  </defs>
  <rect width="{width}" height="{height}" rx="16" fill="url(#bg)" stroke="#1f2937" stroke-width="1.5"/>
  <g font-family="{FONT}">
    <text x="32" y="36" fill="#f8fafc" font-size="18" font-weight="700">{escape(title)}</text>
    <text x="32" y="56" fill="#94a3b8" font-size="12">{escape(subtitle)}</text>
{body}
  </g>
</svg>
"""


def polyline_pts(xs: list[float], ys: list[float]) -> str:
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))


def build_batch_1_2() -> dict[str, str]:
    svgs: dict[str, str] = {}

    # 1. 股票涨跌的底层原理: Order book + Davis double-click/kill
    svgs["stock-price-mechanics.svg"] = svg_wrap(
        "股票涨跌的双层引擎：微观订单簿边际定价 × 中长期 EPS × PE 戴维斯双击",
        "短期价格由“最后 1 手边际成交”改写全公司市值；中长期回报由盈利增长（EPS）与估值倍数（PE）相乘决定",
        """    <!-- Left Panel: Order Book -->
    <rect x="32" y="76" width="430" height="332" rx="12" fill="#0f172a" stroke="#1e293b"/>
    <text x="50" y="102" fill="#38bdf8" font-size="14" font-weight="700">引擎 A：短期微观——订单簿与边际定价</text>
    <text x="50" y="122" fill="#94a3b8" font-size="11.5">总股本 10 亿股 · 只需少量主动买/卖单即可撬动百亿市值</text>

    <!-- Ask levels -->
    <rect x="52" y="138" width="390" height="24" rx="5" fill="#2b1215"/>
    <rect x="260" y="138" width="182" height="24" rx="5" fill="#ef4444" fill-opacity="0.24"/>
    <text x="64" y="154" fill="#fca5a5" font-size="12" font-weight="600">卖三  ¥10.03</text>
    <text x="430" y="154" text-anchor="end" fill="#f87171" font-size="12">挂单 850 手</text>

    <rect x="52" y="166" width="390" height="24" rx="5" fill="#2b1215"/>
    <rect x="310" y="166" width="132" height="24" rx="5" fill="#ef4444" fill-opacity="0.24"/>
    <text x="64" y="182" fill="#fca5a5" font-size="12" font-weight="600">卖二  ¥10.02</text>
    <text x="430" y="182" text-anchor="end" fill="#f87171" font-size="12">挂单 420 手</text>

    <rect x="52" y="194" width="390" height="24" rx="5" fill="#2b1215" stroke="#ef4444" stroke-opacity="0.6"/>
    <rect x="360" y="194" width="82" height="24" rx="5" fill="#ef4444" fill-opacity="0.32"/>
    <text x="64" y="210" fill="#fecaca" font-size="12" font-weight="700">卖一  ¥10.01（买方主动吃掉 → 价涨）</text>
    <text x="430" y="210" text-anchor="end" fill="#fca5a5" font-size="12">180 手</text>

    <!-- Mid trade bar -->
    <rect x="52" y="226" width="390" height="30" rx="6" fill="#1e293b" stroke="#fbbf24" stroke-width="1.2"/>
    <text x="247" y="246" text-anchor="middle" fill="#fbbf24" font-size="12.5" font-weight="700">最新成交价 ¥10.00  →  全公司市值 = 10 亿 × 10 = 100 亿</text>

    <!-- Bid levels -->
    <rect x="52" y="264" width="390" height="24" rx="5" fill="#0d221c" stroke="#10b981" stroke-opacity="0.6"/>
    <rect x="330" y="264" width="112" height="24" rx="5" fill="#10b981" fill-opacity="0.28"/>
    <text x="64" y="280" fill="#a7f3d0" font-size="12" font-weight="700">买一  ¥9.99（卖方主动砸穿 → 价跌）</text>
    <text x="430" y="280" text-anchor="end" fill="#34d399" font-size="12">260 手</text>

    <rect x="52" y="292" width="390" height="24" rx="5" fill="#0d221c"/>
    <rect x="275" y="292" width="167" height="24" rx="5" fill="#10b981" fill-opacity="0.22"/>
    <text x="64" y="308" fill="#6ee7b7" font-size="12" font-weight="600">买二  ¥9.98</text>
    <text x="430" y="308" text-anchor="end" fill="#34d399" font-size="12">640 手</text>

    <rect x="52" y="328" width="390" height="64" rx="8" fill="#111827" stroke="#334155"/>
    <text x="66" y="350" fill="#e2e8f0" font-size="12" font-weight="700">核心顿悟：涨跌不是“买的人多、卖的人少”</text>
    <text x="66" y="370" fill="#94a3b8" font-size="11.5">每一笔成交买卖股数永远相等；真正推动价格的是</text>
    <text x="66" y="386" fill="#34d399" font-size="11.5" font-weight="600">“哪一方更急于成交，愿意主动跨过买卖价差去吃对方挂单”</text>

    <!-- Right Panel: Davis Double-Click Matrix -->
    <rect x="484" y="76" width="444" height="332" rx="12" fill="#0f172a" stroke="#1e293b"/>
    <text x="502" y="102" fill="#34d399" font-size="14" font-weight="700">引擎 B：中长期——市值 = EPS × PE 戴维斯四象限</text>
    <text x="502" y="122" fill="#94a3b8" font-size="11.5">盈利（称重机）× 估值情绪（投票机）的乘数效应</text>

    <!-- 2x2 Matrix -->
    <rect x="504" y="140" width="196" height="106" rx="10" fill="#0c2920" stroke="#10b981" stroke-width="1.6"/>
    <text x="602" y="164" text-anchor="middle" fill="#34d399" font-size="13.5" font-weight="700">🚀 戴维斯双击</text>
    <text x="602" y="186" text-anchor="middle" fill="#e2e8f0" font-size="12">EPS ↑ 50% × PE ↑ 50%</text>
    <text x="602" y="208" text-anchor="middle" fill="#6ee7b7" font-size="14" font-weight="800">股价 = 1.5×1.5 = +125%</text>
    <text x="602" y="230" text-anchor="middle" fill="#94a3b8" font-size="11">最佳买点：低 PE + 业绩拐点</text>

    <rect x="714" y="140" width="196" height="106" rx="10" fill="#1e1b10" stroke="#f59e0b" stroke-width="1.4"/>
    <text x="812" y="164" text-anchor="middle" fill="#fbbf24" font-size="13.5" font-weight="700">⚖️ 业绩消化估值</text>
    <text x="812" y="186" text-anchor="middle" fill="#e2e8f0" font-size="12">EPS ↑ 50% × PE ↓ 40%</text>
    <text x="812" y="208" text-anchor="middle" fill="#fcd34d" font-size="14" font-weight="800">股价 = 1.5×0.6 = −10%</text>
    <text x="812" y="230" text-anchor="middle" fill="#94a3b8" font-size="11">2021 买贵白马：赚业绩亏估值</text>

    <rect x="504" y="258" width="196" height="106" rx="10" fill="#172033" stroke="#38bdf8" stroke-width="1.4"/>
    <text x="602" y="282" text-anchor="middle" fill="#38bdf8" font-size="13.5" font-weight="700">🎈 纯情绪拔估值</text>
    <text x="602" y="304" text-anchor="middle" fill="#e2e8f0" font-size="12">EPS 持平 × PE ↑ 80%</text>
    <text x="602" y="326" text-anchor="middle" fill="#7dd3fc" font-size="14" font-weight="800">快涨快跌 · 博弈资金</text>
    <text x="602" y="348" text-anchor="middle" fill="#94a3b8" font-size="11">靠降息/主题催化，无盈利易回撤</text>

    <rect x="714" y="258" width="196" height="106" rx="10" fill="#2b1215" stroke="#ef4444" stroke-width="1.6"/>
    <text x="812" y="282" text-anchor="middle" fill="#f87171" font-size="13.5" font-weight="700">💀 戴维斯双杀</text>
    <text x="812" y="304" text-anchor="middle" fill="#e2e8f0" font-size="12">EPS ↓ 40% × PE ↓ 50%</text>
    <text x="812" y="326" text-anchor="middle" fill="#fca5a5" font-size="14" font-weight="800">股价 = 0.6×0.5 = −70%</text>
    <text x="812" y="348" text-anchor="middle" fill="#94a3b8" font-size="11">高估值追周期顶/伪成长最惨结局</text>

    <text x="706" y="392" text-anchor="middle" fill="#cbd5e1" font-size="11.5">实战铁律：长期复利必须站在左侧（EPS 向上 + 拒绝极端高 PE）</text>""",
    )

    # 2. 康波周期理论: 5 Kondratiev waves + 4 seasons
    xs = [60 + i * 8.4 for i in range(101)]
    ys = [215 - 78 * math.sin((i / 20.0) * 2 * math.pi - math.pi / 2) for i in range(101)]
    wave_pts = polyline_pts(xs, ys)
    svgs["kondratiev-wave.svg"] = svg_wrap(
        "康波周期（50–60 年技术长波）：五轮历史长波与四季大类资产坐标",
        "长波由通用技术革命（蒸汽→铁路→电气→汽车石油→信息技术→AI/能源）驱动，单轮含回升/繁荣/衰退/萧条四季",
        f"""    <!-- Subtle baseline -->
    <line x1="56" y1="215" x2="910" y2="215" stroke="#334155" stroke-width="1.2" stroke-dasharray="5,4"/>
    <text x="48" y="138" text-anchor="end" fill="#34d399" font-size="11">繁荣顶</text>
    <text x="48" y="219" text-anchor="end" fill="#94a3b8" font-size="11">中枢</text>
    <text x="48" y="295" text-anchor="end" fill="#f87171" font-size="11">萧条底</text>

    <!-- 5 wave peaks -->
    <polyline fill="none" stroke="#38bdf8" stroke-width="3.2" points="{wave_pts}"/>

    <!-- Wave markers -->
    <circle cx="144" cy="137" r="5" fill="#34d399"/>
    <text x="144" y="102" text-anchor="middle" fill="#f8fafc" font-size="12" font-weight="700">第一波</text>
    <text x="144" y="118" text-anchor="middle" fill="#94a3b8" font-size="10.5">1780–1840 蒸汽机/纺织</text>

    <circle cx="312" cy="137" r="5" fill="#34d399"/>
    <text x="312" y="102" text-anchor="middle" fill="#f8fafc" font-size="12" font-weight="700">第二波</text>
    <text x="312" y="118" text-anchor="middle" fill="#94a3b8" font-size="10.5">1840–1890 铁路/钢铁</text>

    <circle cx="480" cy="137" r="5" fill="#34d399"/>
    <text x="480" y="102" text-anchor="middle" fill="#f8fafc" font-size="12" font-weight="700">第三波</text>
    <text x="480" y="118" text-anchor="middle" fill="#94a3b8" font-size="10.5">1890–1940 电气/化工</text>

    <circle cx="648" cy="137" r="5" fill="#34d399"/>
    <text x="648" y="102" text-anchor="middle" fill="#f8fafc" font-size="12" font-weight="700">第四波</text>
    <text x="648" y="118" text-anchor="middle" fill="#94a3b8" font-size="10.5">1940–1982 汽车/石油</text>

    <circle cx="816" cy="137" r="6" fill="#fbbf24" stroke="#fef3c7" stroke-width="2"/>
    <text x="816" y="102" text-anchor="middle" fill="#fbbf24" font-size="12" font-weight="700">第五波→第六波</text>
    <text x="816" y="118" text-anchor="middle" fill="#fde68a" font-size="10.5">1982–今 IT/互联网 → AI</text>

    <!-- Bottom 4 Season Asset Cards -->
    <rect x="32" y="316" width="214" height="96" rx="10" fill="#0d221c" stroke="#10b981"/>
    <text x="139" y="340" text-anchor="middle" fill="#34d399" font-size="13" font-weight="700">🌱 春·回升期（复苏）</text>
    <text x="46" y="362" fill="#e2e8f0" font-size="11.5">新技术商业化落地、低通胀</text>
    <text x="46" y="382" fill="#6ee7b7" font-size="11.5" font-weight="600">占优：科技成长股 + 宽基权益</text>
    <text x="46" y="400" fill="#94a3b8" font-size="10.5">避开：纯防御现金踏空复利</text>

    <rect x="259" y="316" width="214" height="96" rx="10" fill="#1e1b10" stroke="#f59e0b"/>
    <text x="366" y="340" text-anchor="middle" fill="#fbbf24" font-size="13" font-weight="700">☀️ 夏·繁荣期（滞胀尾）</text>
    <text x="273" y="362" fill="#e2e8f0" font-size="11.5">产能逼近极限、资源通胀抬头</text>
    <text x="273" y="382" fill="#fcd34d" font-size="11.5" font-weight="600">占优：大宗商品 + 能源 + 黄金</text>
    <text x="273" y="400" fill="#94a3b8" font-size="10.5">警惕：长久期国债遭通胀杀伤</text>

    <rect x="486" y="316" width="214" height="96" rx="10" fill="#172033" stroke="#38bdf8"/>
    <text x="593" y="340" text-anchor="middle" fill="#38bdf8" font-size="13" font-weight="700">🍂 秋·衰退期（金融泡沫）</text>
    <text x="500" y="362" fill="#e2e8f0" font-size="11.5">实体回报下降、信用金融化扩张</text>
    <text x="500" y="382" fill="#7dd3fc" font-size="11.5" font-weight="600">占优：优质股债双牛 + 核心资产</text>
    <text x="500" y="400" fill="#94a3b8" font-size="10.5">警惕：末期资产估值极度泡沫化</text>

    <rect x="713" y="316" width="215" height="96" rx="10" fill="#2b1215" stroke="#ef4444"/>
    <text x="820" y="340" text-anchor="middle" fill="#f87171" font-size="13" font-weight="700">❄️ 冬·萧条期（债务出清）</text>
    <text x="727" y="362" fill="#e2e8f0" font-size="11.5">去杠杆、地缘摩擦、旧产业出清</text>
    <text x="727" y="382" fill="#fca5a5" font-size="11.5" font-weight="600">占优：现金/高评级国债 + 黄金</text>
    <text x="727" y="400" fill="#94a3b8" font-size="10.5">禁忌：绝不加杠杆硬扛债务通缩</text>""",
    )

    # 3. CPI与PPI通胀传导与资产定价
    svgs["cpi-ppi-transmission.svg"] = svg_wrap(
        "CPI 与 PPI 通胀传导链、剪刀差利润分配与中美通胀体制分化",
        "上游 PPI 成本能否顺利传导给下游 CPI，决定中游制造与消费企业的毛利率扩张还是挤压",
        """    <!-- Top Transmission Chain -->
    <rect x="32" y="78" width="262" height="122" rx="12" fill="#1e1b10" stroke="#f59e0b" stroke-width="1.6"/>
    <text x="163" y="104" text-anchor="middle" fill="#fbbf24" font-size="14" font-weight="700">① 上游原材料 · PPI（出厂价）</text>
    <text x="48" y="128" fill="#e2e8f0" font-size="12">• 原油、铜铝、煤炭、化工品</text>
    <text x="48" y="150" fill="#e2e8f0" font-size="12">• 波动大、高弹性、领先企业盈利</text>
    <text x="48" y="172" fill="#fcd34d" font-size="11.5">核心看：工业品补库/产能供给约束</text>

    <line x1="294" y1="139" x2="342" y2="139" stroke="#f59e0b" stroke-width="2.2" marker-end="url(#arrow)"/>
    <text x="318" y="128" text-anchor="middle" fill="#94a3b8" font-size="10.5">成本传导</text>

    <rect x="348" y="78" width="264" height="122" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.6"/>
    <text x="480" y="104" text-anchor="middle" fill="#38bdf8" font-size="14" font-weight="700">② 中游制造 · 利润剪刀差阀</text>
    <text x="364" y="128" fill="#e2e8f0" font-size="11">• CPI−PPI &gt; 0：原料跌/售价稳 → 扩毛利</text>
    <text x="364" y="150" fill="#e2e8f0" font-size="11">• PPI−CPI &gt; 0：原料涨/传不动 → 压利润</text>
    <text x="364" y="172" fill="#7dd3fc" font-size="11.5">决定项：行业集中度与议价权护城河</text>

    <line x1="612" y1="139" x2="660" y2="139" stroke="#38bdf8" stroke-width="2.2" marker-end="url(#arrow)"/>
    <text x="636" y="128" text-anchor="middle" fill="#94a3b8" font-size="10.5">终端定价</text>

    <rect x="666" y="78" width="262" height="122" rx="12" fill="#0d221c" stroke="#10b981" stroke-width="1.6"/>
    <text x="797" y="104" text-anchor="middle" fill="#34d399" font-size="14" font-weight="700">③ 终端消费 · CPI / 核心 PCE</text>
    <text x="682" y="128" fill="#e2e8f0" font-size="12">• 食品/能源（易挥发）+ 服务/房租（粘性）</text>
    <text x="682" y="150" fill="#e2e8f0" font-size="12">• 美联储锚定核心 PCE（医疗权重高）</text>
    <text x="682" y="172" fill="#6ee7b7" font-size="11.5">拐点先看「3个月环比年化」而非同比</text>

    <!-- Bottom Dual Regime Comparison -->
    <rect x="32" y="224" width="440" height="184" rx="12" fill="#2b1215" stroke="#ef4444" stroke-width="1.4"/>
    <text x="52" y="252" fill="#f87171" font-size="14.5" font-weight="700">🔥 通胀主导体制（例：美国 2022–2026 服务粘性）</text>
    <text x="52" y="278" fill="#e2e8f0" font-size="12">• 市场定价逻辑：好消息（经济过热）= 坏消息（央行更鹰）</text>
    <text x="52" y="302" fill="#e2e8f0" font-size="12">• 股债相关性转正：通胀失控时股票与长债同步下跌（60/40 失灵）</text>
    <text x="52" y="326" fill="#fca5a5" font-size="12" font-weight="600">• 核心盯盘：超级核心服务通胀（剔房租服务）+ 平均时薪环比</text>
    <text x="52" y="352" fill="#94a3b8" font-size="11.5">• 相对占优：短久期现金/TIPS、能源上游、高定价权必选龙头</text>
    <text x="52" y="376" fill="#94a3b8" font-size="11.5">• 高危承压：无现金流远期故事股 + 超长久期名义国债</text>

    <rect x="488" y="224" width="440" height="184" rx="12" fill="#172033" stroke="#38bdf8" stroke-width="1.4"/>
    <text x="508" y="252" fill="#38bdf8" font-size="14.5" font-weight="700">❄️ 低通胀/产能出清体制（例：中国 2023–2025）</text>
    <text x="508" y="278" fill="#e2e8f0" font-size="12">• 特征：PPI 长期负区间、CPI 贴近零轴、名义 GDP 低于实际 GDP</text>
    <text x="508" y="302" fill="#e2e8f0" font-size="12">• 股债跷跷板显著：无风险利率下行，长债走牛 + 红利股受益</text>
    <text x="508" y="326" fill="#7dd3fc" font-size="12" font-weight="600">• 反转三重共振信号：PPI 环比转正 + 核心 CPI 回升 + 工业利润改善</text>
    <text x="508" y="352" fill="#94a3b8" font-size="11.5">• 相对占优：高股息类债红利、长久期国债、出海赚美元龙头</text>
    <text x="508" y="376" fill="#94a3b8" font-size="11.5">• 高危承压：无壁垒内卷制造业（陷入价格战与通缩陷阱）</text>""",
    )

    # 4. 非农就业数据（NFP）深度解析
    svgs["nfp-dual-survey.svg"] = svg_wrap(
        "美国非农就业（NFP）双调查架构、基准修正与萨姆规则失效边界",
        "每月第一个周五 20:30/21:30 发布：同时包含“企业调查（CES）”与“家庭调查（CPS）”，读懂分歧才能避免被标题数字戏耍",
        """    <!-- Left: Establishment Survey -->
    <rect x="32" y="78" width="424" height="168" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.6"/>
    <text x="50" y="104" fill="#38bdf8" font-size="14" font-weight="700">调查 A：企业调查（CES · 抽样约 12 万家企业）</text>
    <text x="50" y="130" fill="#f8fafc" font-size="12.5" font-weight="600">产出核心指标：新增非农就业人数（NFP）+ 平均时薪</text>
    <text x="50" y="154" fill="#cbd5e1" font-size="12">• 统计“岗位数”：一人打两份兼职算 2 个就业</text>
    <text x="50" y="176" fill="#cbd5e1" font-size="12">• 含“生死模型”估算新成立/倒闭小企业，拐点容易高估</text>
    <text x="50" y="198" fill="#fbbf24" font-size="11.5" font-weight="600">• 必须同步看：前两个月下修幅度 + 8月年度 QCEW 基准修正</text>
    <text x="50" y="222" fill="#94a3b8" font-size="11">例：2024 年 8 月初步基准修正一次性下修 81.8 万个岗位</text>

    <!-- Right: Household Survey -->
    <rect x="504" y="78" width="424" height="168" rx="12" fill="#0f172a" stroke="#a855f7" stroke-width="1.6"/>
    <text x="522" y="104" fill="#c084fc" font-size="14" font-weight="700">调查 B：家庭调查（CPS · 抽样约 6 万户家庭）</text>
    <text x="522" y="130" fill="#f8fafc" font-size="12.5" font-weight="600">产出核心指标：失业率（U-3）+ 劳动参与率</text>
    <text x="522" y="154" fill="#cbd5e1" font-size="12">• 统计“就业人数”：覆盖个体户/零工，一人打两份工只算 1 人</text>
    <text x="522" y="176" fill="#cbd5e1" font-size="12">• 样本较小，单月波动噪音大，需看 3 个月移动平均</text>
    <text x="522" y="198" fill="#34d399" font-size="11.5" font-weight="600">• 拆解失业率上升原因：是“企业裁员”还是“新移民/复工供给增加”？</text>
    <text x="522" y="222" fill="#94a3b8" font-size="11">同样失业率 +0.5%，裁员驱动 = 衰退，供给扩张驱动 = 软着陆</text>

    <!-- Middle VS badge -->
    <circle cx="480" cy="162" r="20" fill="#1e293b" stroke="#64748b" stroke-width="1.5"/>
    <text x="480" y="167" text-anchor="middle" fill="#f8fafc" font-size="12" font-weight="800">VS</text>

    <!-- Bottom: Sahm Rule & 3-Step Verification -->
    <rect x="32" y="266" width="896" height="146" rx="12" fill="#0d221c" stroke="#10b981" stroke-width="1.4"/>
    <text x="52" y="294" fill="#34d399" font-size="14" font-weight="700">萨姆规则（Sahm Rule）与 2024 失效教训：交叉核验衰退真伪的三道滤网</text>
    <text x="52" y="318" fill="#e2e8f0" font-size="12">经典触发定义：失业率 3 个月均值 − 过去 12 个月最低值 ≥ 0.50 个百分点（1960–2020 历史衰退命中率 100%）</text>

    <rect x="52" y="334" width="272" height="62" rx="8" fill="#0f172a" stroke="#334155"/>
    <text x="66" y="356" fill="#fbbf24" font-size="12" font-weight="700">滤网 1：周度初请失业金</text>
    <text x="66" y="376" fill="#cbd5e1" font-size="11.5">真实裁员潮必然伴随初请人数突破</text>
    <text x="66" y="390" fill="#cbd5e1" font-size="11.5">30 万+ 并持续上行（高频防误判）</text>

    <rect x="344" y="334" width="272" height="62" rx="8" fill="#0f172a" stroke="#334155"/>
    <text x="358" y="356" fill="#38bdf8" font-size="12" font-weight="700">滤网 2：永久性失业占比</text>
    <text x="358" y="376" fill="#cbd5e1" font-size="11.5">区分“临时休假/新入劳动力”与</text>
    <text x="358" y="390" fill="#cbd5e1" font-size="11.5">“永久性裁员（Permanent Losers）”</text>

    <rect x="636" y="334" width="272" height="62" rx="8" fill="#0f172a" stroke="#334155"/>
    <text x="650" y="356" fill="#34d399" font-size="12" font-weight="700">滤网 3：信用利差 + 工时</text>
    <text x="650" y="376" fill="#cbd5e1" font-size="11.5">每周工时缩短 + HY 信用利差走阔</text>
    <text x="650" y="390" fill="#cbd5e1" font-size="11.5">共振才确认真实衰退（2024 未共振）</text>""",
    )

    # 5. 财政政策、主权债务与财政主导机制
    svgs["fiscal-dominance.svg"] = svg_wrap(
        "主权债务可持续性（r vs g 方程）与「财政主导」传导机制",
        "当国债规模庞大且实际利率 r 持续高于经济增速 g 时，财政部发债节奏（QRA）会反向约束央行货币政策并推升长端期限溢价",
        """    <!-- Formula Banner -->
    <rect x="32" y="76" width="896" height="68" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="480" y="104" text-anchor="middle" fill="#38bdf8" font-size="15.5" font-weight="700">债务动态核心方程： Δ(债务 / GDP)  ≈  ( r − g ) × (债务 / GDP)  +  基本财政赤字率</text>
    <text x="480" y="128" text-anchor="middle" fill="#94a3b8" font-size="12">r = 政府平均融资利率 · g = 名义 GDP 增速（实际增速 + 通胀） · 当 r &gt; g 且赤字居高不下，债务/GDP 将内生滚雪球扩张</text>

    <!-- Left Path: r < g Benign -->
    <rect x="32" y="164" width="280" height="244" rx="12" fill="#0d221c" stroke="#10b981" stroke-width="1.5"/>
    <text x="172" y="192" text-anchor="middle" fill="#34d399" font-size="14" font-weight="700">良性区间：r &lt; g（自然化债）</text>
    <text x="48" y="218" fill="#e2e8f0" font-size="12">• 经济名义增速跑赢国债利息</text>
    <text x="48" y="242" fill="#e2e8f0" font-size="12">• 财政赤字有充分反周期空间</text>
    <text x="48" y="266" fill="#e2e8f0" font-size="12">• 央行专注通胀与就业（货币主导）</text>
    <rect x="48" y="290" width="248" height="96" rx="8" fill="#064e3b" fill-opacity="0.45" stroke="#10b981"/>
    <text x="172" y="314" text-anchor="middle" fill="#6ee7b7" font-size="12.5" font-weight="700">历史案例：1945–1970 美国</text>
    <text x="60" y="336" fill="#d1fae5" font-size="11.5">二战后债务/GDP 高达 118%，靠高增长</text>
    <text x="60" y="354" fill="#d1fae5" font-size="11.5">与温和金融抑制（压低 r）25 年降至 35%</text>
    <text x="60" y="374" fill="#a7f3d0" font-size="11">资产表现：股票长牛，债市平稳</text>

    <!-- Right Path: Fiscal Dominance Spiral -->
    <rect x="334" y="164" width="594" height="244" rx="12" fill="#1c1215" stroke="#ef4444" stroke-width="1.5"/>
    <text x="631" y="192" text-anchor="middle" fill="#f87171" font-size="14.5" font-weight="700">高危体制：「财政主导（Fiscal Dominance）」传导链</text>

    <rect x="354" y="210" width="166" height="86" rx="10" fill="#0f172a" stroke="#f59e0b"/>
    <text x="437" y="234" text-anchor="middle" fill="#fbbf24" font-size="12.5" font-weight="700">① 巨额赤字 + 高利息</text>
    <text x="437" y="256" text-anchor="middle" fill="#cbd5e1" font-size="11">年利息支出突破万亿美元</text>
    <text x="437" y="274" text-anchor="middle" fill="#cbd5e1" font-size="11">被迫靠借新还旧滚大供给</text>

    <line x1="520" y1="253" x2="548" y2="253" stroke="#f59e0b" stroke-width="2" marker-end="url(#arrow)"/>

    <rect x="554" y="210" width="166" height="86" rx="10" fill="#0f172a" stroke="#ef4444"/>
    <text x="637" y="234" text-anchor="middle" fill="#f87171" font-size="12.5" font-weight="700">② QRA 长债供给冲击</text>
    <text x="637" y="256" text-anchor="middle" fill="#cbd5e1" font-size="11">2/5/8/11 月季度再融资</text>
    <text x="637" y="274" text-anchor="middle" fill="#cbd5e1" font-size="11">长债增发 → 期限溢价飙升</text>

    <line x1="720" y1="253" x2="748" y2="253" stroke="#ef4444" stroke-width="2" marker-end="url(#arrow-red)"/>

    <rect x="754" y="210" width="154" height="86" rx="10" fill="#2b1215" stroke="#ef4444"/>
    <text x="831" y="234" text-anchor="middle" fill="#fca5a5" font-size="12.5" font-weight="700">③ 货币政策被绑架</text>
    <text x="831" y="256" text-anchor="middle" fill="#e2e8f0" font-size="11">加息反推高利息赤字</text>
    <text x="831" y="274" text-anchor="middle" fill="#e2e8f0" font-size="11">终局倾向容忍更高通胀</text>

    <rect x="354" y="314" width="554" height="76" rx="10" fill="#0f172a" stroke="#334155"/>
    <text x="372" y="338" fill="#fbbf24" font-size="12.5" font-weight="700">投资含义（为什么近年黄金与长期国债走势出现历史性背离？）</text>
    <text x="372" y="360" fill="#e2e8f0" font-size="11.5">• 财政主导环境下，超长期名义国债面临“发债供给 + 通胀中枢抬升”双杀，不再是无脑避险神盾</text>
    <text x="372" y="378" fill="#34d399" font-size="11.5">• 具备稀缺性与主权信用对冲属性的黄金、TIPS 与现金流强劲的优质实物/权益资产战略权重上升</text>""",
    )

    # 6. 美联储如何根据CPI、PPI与非农决策
    svgs["fed-reaction-function.svg"] = svg_wrap(
        "美联储双目标决策矩阵（通胀 vs 就业）：四大情景出牌顺序",
        "法定双重使命：物价稳定（核心 PCE ≈ 2%）与充分就业；当两大目标冲突时，谁偏离目标更远、谁就握有优先权",
        """    <!-- Axes labels -->
    <text x="480" y="88" text-anchor="middle" fill="#f87171" font-size="13" font-weight="700">↑ 通胀高于目标且具粘性（核心 PCE &gt; 2.5%）</text>
    <text x="480" y="424" text-anchor="middle" fill="#38bdf8" font-size="13" font-weight="700">↓ 通胀温和回落至目标区（核心 PCE ≤ 2.2%）</text>
    <text x="38" y="252" fill="#34d399" font-size="12.5" font-weight="700">← 就业强劲</text>
    <text x="922" y="252" text-anchor="end" fill="#fbbf24" font-size="12.5" font-weight="700">就业降温/衰退 →</text>

    <!-- 2x2 Quadrant Cards -->
    <!-- Top Left: Overheating -->
    <rect x="115" y="102" width="352" height="142" rx="12" fill="#2b1215" stroke="#ef4444" stroke-width="1.6"/>
    <text x="135" y="128" fill="#f87171" font-size="14" font-weight="700">① 经济过热（高通胀 + 强就业）</text>
    <text x="135" y="152" fill="#fca5a5" font-size="12.5" font-weight="700">联储出牌：果断加息 / Higher for Longer</text>
    <text x="135" y="176" fill="#e2e8f0" font-size="11.5">• 例：2022–2023 年激进加息 525 bp</text>
    <text x="135" y="198" fill="#cbd5e1" font-size="11.5">• 信号权重：核心 CPI/PCE 环比 &gt; 薪资 &gt; 非农</text>
    <text x="135" y="220" fill="#94a3b8" font-size="11">• 市场：杀估值，现金/短债/美元相对抗跌</text>

    <!-- Top Right: Stagflation -->
    <rect x="493" y="102" width="352" height="142" rx="12" fill="#23180c" stroke="#f59e0b" stroke-width="1.6"/>
    <text x="513" y="128" fill="#fbbf24" font-size="14" font-weight="700">② 滞胀三体难题（高通胀 + 弱就业）★最棘手</text>
    <text x="513" y="152" fill="#fde68a" font-size="12.5" font-weight="700">联储出牌：观望拖延 → 先保通胀信誉，除非失业失控</text>
    <text x="513" y="176" fill="#e2e8f0" font-size="11.5">• 例：1970s 沃尔克时刻 / 2025–2026 关税与能源粘性</text>
    <text x="513" y="198" fill="#cbd5e1" font-size="11.5">• 降息怕二次通胀，加息怕硬着陆，政策空间锁死</text>
    <text x="513" y="220" fill="#94a3b8" font-size="11">• 市场：波动剧烈，大宗/黄金/防御高股息抗压</text>

    <!-- Bottom Left: Goldilocks -->
    <rect x="115" y="262" width="352" height="142" rx="12" fill="#0d221c" stroke="#10b981" stroke-width="1.6"/>
    <text x="135" y="288" fill="#34d399" font-size="14" font-weight="700">③ 金发姑娘（低通胀 + 强就业）★风险资产天堂</text>
    <text x="135" y="312" fill="#6ee7b7" font-size="12.5" font-weight="700">联储出牌：预防式温和降息（1995 / 2019 / 2024秋）</text>
    <text x="135" y="336" fill="#e2e8f0" font-size="11.5">• 实际利率无需维持过高，缓慢向中性利率 r* 回归</text>
    <text x="135" y="358" fill="#cbd5e1" font-size="11.5">• 盈利韧性 + 贴现率缓降 = 股市最容易走慢牛</text>
    <text x="135" y="380" fill="#94a3b8" font-size="11">• 市场：成长股、宽基指数与信用债全面受益</text>

    <!-- Bottom Right: Recession -->
    <rect x="493" y="262" width="352" height="142" rx="12" fill="#172033" stroke="#38bdf8" stroke-width="1.6"/>
    <text x="513" y="288" fill="#38bdf8" font-size="14" font-weight="700">④ 衰退通缩（低通胀 + 就业崩塌）</text>
    <text x="513" y="312" fill="#7dd3fc" font-size="11.5" font-weight="700">联储出牌：衰退式暴力降息（50bp+）+ 停止 QT / 重启 QE</text>
    <text x="513" y="336" fill="#e2e8f0" font-size="11.5">• 例：2001、2008、2020 年紧急降息救市</text>
    <text x="513" y="358" fill="#cbd5e1" font-size="11.5">• 注意：衰退式降息初期股市常先大跌（EPS 下修压过降息）</text>
    <text x="513" y="380" fill="#94a3b8" font-size="11">• 市场：长久期国债大牛市，权益等待信用利差见顶再抄底</text>""",
    )

    # 7. 美联储利率政策与美债收益率: Yield curve shapes & decomposition
    svgs["yield-curve-anatomy.svg"] = svg_wrap(
        "美债收益率曲线拆解、三种核心形态与牛陡/熊陡信号含义",
        "10Y 美债名义利率 = 未来 10 年预期政策利率均值 + 期限溢价（Term Premium） = 实际利率 (TIPS) + 通胀预期",
        """    <!-- Left: Yield Curve Shapes -->
    <rect x="32" y="76" width="466" height="332" rx="12" fill="#0f172a" stroke="#1e293b"/>
    <text x="50" y="102" fill="#f8fafc" font-size="14" font-weight="700">美债收益率曲线三大经典形态（2Y → 10Y → 30Y）</text>
    <line x1="76" y1="336" x2="466" y2="336" stroke="#475569" stroke-width="1.5"/>
    <line x1="76" y1="126" x2="76" y2="336" stroke="#475569" stroke-width="1.5"/>
    <text x="112" y="354" text-anchor="middle" fill="#94a3b8" font-size="11">3M</text>
    <text x="200" y="354" text-anchor="middle" fill="#94a3b8" font-size="11">2Y (政策锚)</text>
    <text x="322" y="354" text-anchor="middle" fill="#94a3b8" font-size="11">10Y (估值锚)</text>
    <text x="436" y="354" text-anchor="middle" fill="#94a3b8" font-size="11">30Y (财政锚)</text>

    <!-- Normal curve (green) -->
    <path d="M 96 296 Q 210 250 322 222 T 448 198" fill="none" stroke="#10b981" stroke-width="3"/>
    <text x="454" y="196" fill="#34d399" font-size="11.5" font-weight="700">正向</text>
    <!-- Flat curve (amber) -->
    <path d="M 96 232 Q 210 228 322 226 T 448 224" fill="none" stroke="#f59e0b" stroke-width="2.4" stroke-dasharray="6,4"/>
    <text x="454" y="229" fill="#fbbf24" font-size="11.5" font-weight="700">平坦</text>
    <!-- Inverted curve (red) -->
    <path d="M 96 154 Q 200 176 322 216 T 448 206" fill="none" stroke="#ef4444" stroke-width="3"/>
    <text x="102" y="144" fill="#f87171" font-size="11.5" font-weight="700">倒挂（2Y &gt; 10Y：紧缩末期预警）</text>

    <rect x="52" y="366" width="426" height="32" rx="6" fill="#1e293b"/>
    <text x="265" y="386" text-anchor="middle" fill="#cbd5e1" font-size="11.5">关键警示：衰退往往不是在“倒挂最深时”爆发，而是在倒挂解除转“牛陡”后</text>

    <!-- Right: Bull Steepener vs Bear Steepener + Duration -->
    <rect x="516" y="76" width="412" height="160" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.4"/>
    <text x="534" y="102" fill="#38bdf8" font-size="14" font-weight="700">解除倒挂的两种截然不同走法（陡峭化）</text>
    <rect x="534" y="116" width="182" height="106" rx="8" fill="#0d221c" stroke="#10b981"/>
    <text x="625" y="138" text-anchor="middle" fill="#34d399" font-size="12.5" font-weight="700">牛陡（Bull Steepener）</text>
    <text x="544" y="160" fill="#e2e8f0" font-size="11">2Y 暴跌速度 &gt; 10Y 下跌</text>
    <text x="544" y="178" fill="#cbd5e1" font-size="11">含义：市场抢跑衰退降息</text>
    <text x="544" y="198" fill="#6ee7b7" font-size="11" font-weight="600">短/中债大涨，警惕股市补跌</text>

    <rect x="728" y="116" width="182" height="106" rx="8" fill="#2b1215" stroke="#ef4444"/>
    <text x="819" y="138" text-anchor="middle" fill="#f87171" font-size="12.5" font-weight="700">熊陡（Bear Steepener）</text>
    <text x="738" y="160" fill="#e2e8f0" font-size="11">10Y/30Y 飙升 &gt; 2Y 变动</text>
    <text x="738" y="178" fill="#cbd5e1" font-size="11">含义：通胀再起或发债溢价</text>
    <text x="738" y="198" fill="#fca5a5" font-size="11" font-weight="600">长债与高估值成长股双杀</text>

    <rect x="516" y="252" width="412" height="156" rx="12" fill="#0f172a" stroke="#a855f7" stroke-width="1.4"/>
    <text x="534" y="278" fill="#c084fc" font-size="14" font-weight="700">债券价格对利率的敏感度：久期（Duration）与凸性</text>
    <text x="534" y="304" fill="#f8fafc" font-size="12.5" font-weight="600">价格变动 ≈ − 修正久期 × Δy  +  ½ × 凸性 × (Δy)²</text>
    <text x="534" y="330" fill="#cbd5e1" font-size="11.5">• 2Y 短债（久期 ~1.9）：利率 +1%，净值仅跌约 −1.9%</text>
    <text x="534" y="352" fill="#cbd5e1" font-size="11.5">• 30Y 超长债/TLT（久期 ~17）：利率 +1%，净值暴跌 −17%！</text>
    <text x="534" y="376" fill="#fbbf24" font-size="11.5" font-weight="600">• 实盘铁律：赌超长债本质是做高波动利率趋势交易，而非稳健固收</text>""",
    )

    # 8. 信用周期、信用利差与金融危机传导机制
    svgs["credit-spread-cycle.svg"] = svg_wrap(
        "信用周期、高收益债信用利差（HY Spread）三档红绿灯与明斯基时刻",
        "股票投资人常沉迷叙事，而债券市场的信用利差（垃圾债收益率 − 同期限国债）是全市场最诚实的系统性危机体温计",
        """    <!-- Top 3 Traffic Light Zones -->
    <rect x="32" y="76" width="286" height="136" rx="12" fill="#0d221c" stroke="#10b981" stroke-width="1.6"/>
    <text x="175" y="102" text-anchor="middle" fill="#34d399" font-size="14.5" font-weight="700">🟢 宽松健康区：HY &lt; 4.0%</text>
    <text x="50" y="128" fill="#e2e8f0" font-size="12">• 银行放贷意愿高、企业发债顺畅</text>
    <text x="50" y="150" fill="#cbd5e1" font-size="12">• 风险偏好良好，权益趋势延续</text>
    <text x="50" y="174" fill="#6ee7b7" font-size="11.5" font-weight="600">注意：跌至 &lt;3.0% 极低位时赔率变差</text>
    <text x="50" y="196" fill="#94a3b8" font-size="11">此时垃圾债几乎无风险补偿，谨防自满</text>

    <rect x="337" y="76" width="286" height="136" rx="12" fill="#1e1b10" stroke="#f59e0b" stroke-width="1.6"/>
    <text x="480" y="102" text-anchor="middle" fill="#fbbf24" font-size="14.5" font-weight="700">🟡 压力预警区：4.5% – 6.5%</text>
    <text x="355" y="128" fill="#e2e8f0" font-size="12">• SLOOS 调查显示银行收紧信贷标准</text>
    <text x="355" y="150" fill="#cbd5e1" font-size="12">• 弱资质企业遭遇「再融资墙」违约抬头</text>
    <text x="355" y="174" fill="#fcd34d" font-size="11.5" font-weight="600">操作：清退高负债小盘垃圾股、降杠杆</text>
    <text x="355" y="196" fill="#94a3b8" font-size="11">转向高自由现金流龙头、现金与国债</text>

    <rect x="642" y="76" width="286" height="136" rx="12" fill="#2b1215" stroke="#ef4444" stroke-width="1.6"/>
    <text x="785" y="102" text-anchor="middle" fill="#f87171" font-size="14.5" font-weight="700">🔴 危机踩踏区：HY &gt; 8.0%</text>
    <text x="660" y="128" fill="#e2e8f0" font-size="12">• 2008（20%）/ 2020（10.8%）流动性冻结</text>
    <text x="660" y="150" fill="#cbd5e1" font-size="12">• 庞氏融资者被迫抛售一切优质资产变现</text>
    <text x="660" y="174" fill="#fca5a5" font-size="11.5" font-weight="600">黄金反转买点：等央行兜底 + 利差见顶回落</text>
    <text x="660" y="196" fill="#94a3b8" font-size="11">往往孕育 5–10 年一遇的史诗级底部</text>

    <!-- Bottom Minsky Chain -->
    <rect x="32" y="232" width="896" height="178" rx="12" fill="#0f172a" stroke="#334155"/>
    <text x="52" y="260" fill="#38bdf8" font-size="14" font-weight="700">明斯基金融不稳定假说：为什么“长期稳定”本身就会孕育危机？</text>

    <rect x="52" y="278" width="194" height="106" rx="10" fill="#0d221c" stroke="#10b981"/>
    <text x="149" y="302" text-anchor="middle" fill="#34d399" font-size="13" font-weight="700">1. 对冲型融资</text>
    <text x="149" y="324" text-anchor="middle" fill="#e2e8f0" font-size="11.5">经营现金流足以</text>
    <text x="149" y="342" text-anchor="middle" fill="#e2e8f0" font-size="11.5">覆盖全部本金 + 利息</text>
    <text x="149" y="368" text-anchor="middle" fill="#6ee7b7" font-size="11">危机刚过，风控最严</text>

    <line x1="246" y1="331" x2="274" y2="331" stroke="#64748b" stroke-width="2" marker-end="url(#arrow)"/>

    <rect x="280" y="278" width="194" height="106" rx="10" fill="#1e1b10" stroke="#f59e0b"/>
    <text x="377" y="302" text-anchor="middle" fill="#fbbf24" font-size="13" font-weight="700">2. 投机型融资</text>
    <text x="377" y="324" text-anchor="middle" fill="#e2e8f0" font-size="11.5">现金流仅够付利息，</text>
    <text x="377" y="342" text-anchor="middle" fill="#e2e8f0" font-size="11.5">本金须靠借新还旧展期</text>
    <text x="377" y="368" text-anchor="middle" fill="#fcd34d" font-size="11">牛市中段，杠杆抬头</text>

    <line x1="474" y1="331" x2="502" y2="331" stroke="#f59e0b" stroke-width="2" marker-end="url(#arrow)"/>

    <rect x="508" y="278" width="194" height="106" rx="10" fill="#2b1215" stroke="#ef4444"/>
    <text x="605" y="302" text-anchor="middle" fill="#f87171" font-size="13" font-weight="700">3. 庞氏型融资</text>
    <text x="605" y="324" text-anchor="middle" fill="#e2e8f0" font-size="11.5">连利息都付不起，</text>
    <text x="605" y="342" text-anchor="middle" fill="#e2e8f0" font-size="11.5">全靠资产涨价继续借债</text>
    <text x="605" y="368" text-anchor="middle" fill="#fca5a5" font-size="11">泡沫顶峰，脆弱拉满</text>

    <line x1="702" y1="331" x2="730" y2="331" stroke="#ef4444" stroke-width="2" marker-end="url(#arrow-red)"/>

    <rect x="736" y="278" width="172" height="106" rx="10" fill="#450a0a" stroke="#ef4444" stroke-width="1.8"/>
    <text x="822" y="302" text-anchor="middle" fill="#fecaca" font-size="13.5" font-weight="800">💥 明斯基时刻</text>
    <text x="822" y="326" text-anchor="middle" fill="#fee2e2" font-size="11.5">加息/信贷收缩刺破泡沫</text>
    <text x="822" y="346" text-anchor="middle" fill="#fee2e2" font-size="11.5">抛售→价跌→强平螺旋</text>
    <text x="822" y="368" text-anchor="middle" fill="#fca5a5" font-size="11">唯一解药：央行最后贷款人</text>""",
    )

    # 9. 汇率定价、美元潮汐与全球套息交易
    smile_xs = [64 + i * 3.8 for i in range(101)]
    smile_ys = [308 - 145 * ((i - 50) / 50.0) ** 2 for i in range(101)]
    smile_pts = polyline_pts(smile_xs, smile_ys)
    svgs["dollar-smile-carry.svg"] = svg_wrap(
        "美元微笑理论（Dollar Smile）与全球日元套息交易（Carry Trade）平仓踩踏",
        "为什么美国经济“极强”和全球“极差”时美元都暴涨？而日元骤升又为何能在几天内血洗纳斯达克与新兴市场？",
        f"""    <!-- Left: Dollar Smile -->
    <rect x="32" y="76" width="446" height="332" rx="12" fill="#0f172a" stroke="#1e293b"/>
    <text x="50" y="102" fill="#38bdf8" font-size="14" font-weight="700">美元微笑曲线（DXY 美元指数强弱三象限）</text>
    <line x1="60" y1="334" x2="452" y2="334" stroke="#475569" stroke-width="1.4"/>
    <polyline fill="none" stroke="#38bdf8" stroke-width="3.5" points="{smile_pts}"/>

    <circle cx="72" cy="170" r="6" fill="#ef4444"/>
    <text x="72" y="138" fill="#f87171" font-size="12" font-weight="700">左侧：全球危机避险</text>
    <text x="72" y="155" fill="#cbd5e1" font-size="10.5">资金回流美债现金 → 美元飙升</text>

    <circle cx="254" cy="308" r="6" fill="#10b981"/>
    <text x="254" y="274" text-anchor="middle" fill="#34d399" font-size="12.5" font-weight="700">底部：美国温和放缓 + 全球同步复苏</text>
    <text x="254" y="292" text-anchor="middle" fill="#a7f3d0" font-size="11">美元走弱 ★ 港股 / 新兴市场 / 黄金最佳窗口</text>

    <circle cx="436" cy="170" r="6" fill="#fbbf24"/>
    <text x="454" y="138" text-anchor="end" fill="#fbbf24" font-size="12" font-weight="700">右侧：美国例外论</text>
    <text x="454" y="155" text-anchor="end" fill="#cbd5e1" font-size="10.5">2Y 利差走阔 + AI 吸金 → 美元强</text>

    <rect x="50" y="348" width="410" height="44" rx="8" fill="#111827" stroke="#334155"/>
    <text x="255" y="367" text-anchor="middle" fill="#e2e8f0" font-size="11.5">汇率短中期第一锚 = 两国 2 年期国债利差；</text>
    <text x="255" y="384" text-anchor="middle" fill="#94a3b8" font-size="11">人民币贬值压力期，港股（港币定价、盈利人民币）常遭“汇率+外资流出”双压</text>

    <!-- Right: Yen Carry Trade Unwind -->
    <rect x="496" y="76" width="432" height="332" rx="12" fill="#0f172a" stroke="#f59e0b" stroke-width="1.4"/>
    <text x="514" y="102" fill="#fbbf24" font-size="14" font-weight="700">日元套息交易（Carry Trade）与 2024.8 踩踏链</text>

    <rect x="516" y="120" width="392" height="72" rx="10" fill="#0d221c" stroke="#10b981"/>
    <text x="532" y="144" fill="#34d399" font-size="12.5" font-weight="700">顺风期：坐电梯赚双份钱（低波动吸筹）</text>
    <text x="532" y="166" fill="#e2e8f0" font-size="10.5">借入 0%–0.25% 廉价日元 → 换汇买入 5% 美债 / 纳指 AI / 高息货币</text>
    <text x="532" y="182" fill="#94a3b8" font-size="10.5">既赚高息差，又赚日元持续贬值的汇兑收益（杠杆常加至 5–10 倍）</text>

    <line x1="712" y1="192" x2="712" y2="218" stroke="#ef4444" stroke-width="2" marker-end="url(#arrow-red)"/>
    <text x="726" y="210" fill="#fca5a5" font-size="11" font-weight="700">触发器：日本央行意外加息 + 美联储转鸽</text>

    <rect x="516" y="224" width="392" height="166" rx="10" fill="#2b1215" stroke="#ef4444" stroke-width="1.5"/>
    <text x="532" y="248" fill="#f87171" font-size="13" font-weight="700">逆风期：跳楼梯连环强平（2024 年 8 月 5 日复盘）</text>
    <text x="532" y="274" fill="#e2e8f0" font-size="11">① 美日利差骤缩 → 日元一周暴涨 8%（汇兑瞬间抹平 1.5 年息差）</text>
    <text x="532" y="298" fill="#e2e8f0" font-size="10.5">② 套息基金触发风控强平 → 抛售流动性最好的资产（美股科技/日股）</text>
    <text x="532" y="322" fill="#e2e8f0" font-size="11.5">③ 抛美元买回日元还债 → 进一步推高日元 → 引发下一批杠杆强平</text>
    <text x="532" y="352" fill="#fbbf24" font-size="12" font-weight="700">交易启示：套息平仓砸出的往往是“非基本面流动性坑”，</text>
    <text x="532" y="372" fill="#cbd5e1" font-size="11.5">只要未引发实体经济衰退，波动率（VIX）回落后优质资产常快速修复</text>""",
    )

    # 10. 债券投资与固收配置实操指南
    svgs["bond-duration-barbell.svg"] = svg_wrap(
        "固收配置核心框架：YTM ÷ 久期安全垫 × 三大组合结构对比",
        "买债券最怕“当成无波动存款”去追 30 年超长债；用安全垫公式算清利率回升容错率，按资金期限选结构",
        """    <!-- Top Safety Cushion Box -->
    <rect x="32" y="76" width="896" height="82" rx="12" fill="#0d221c" stroke="#10b981" stroke-width="1.5"/>
    <text x="52" y="104" fill="#34d399" font-size="14.5" font-weight="700">固收第一铁律：年度不亏钱安全垫  ≈  到期收益率 (YTM) ÷ 修正久期 (Duration)</text>
    <text x="52" y="128" fill="#e2e8f0" font-size="12">• 例 A（短债基金：YTM 2.2%，久期 1.1 年）：利率需飙升 +200 bp 才会年度亏损 → 极厚安全垫</text>
    <text x="52" y="148" fill="#fca5a5" font-size="12">• 例 B（30Y 超长国债：YTM 2.1%，久期 19 年）：利率仅回升 +11 bp 就抹平全年票息 → 极薄安全垫（高弹性博弈品）</text>

    <!-- 3 Strategy Cards -->
    <rect x="32" y="178" width="286" height="230" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="175" y="204" text-anchor="middle" fill="#38bdf8" font-size="14" font-weight="700">1. 子弹策略（Bullet）</text>
    <text x="175" y="224" text-anchor="middle" fill="#94a3b8" font-size="11.5">集中买单一到期年限（如全配 5Y）</text>
    <!-- Bar visual -->
    <rect x="74" y="294" width="28" height="16" rx="3" fill="#334155"/>
    <rect x="114" y="286" width="28" height="24" rx="3" fill="#334155"/>
    <rect x="154" y="242" width="42" height="68" rx="4" fill="#38bdf8"/>
    <rect x="208" y="286" width="28" height="24" rx="3" fill="#334155"/>
    <rect x="248" y="294" width="28" height="16" rx="3" fill="#334155"/>
    <text x="175" y="328" text-anchor="middle" fill="#7dd3fc" font-size="11">1Y   3Y     5Y     10Y  30Y</text>
    <text x="48" y="356" fill="#e2e8f0" font-size="11.5">• 适合：明确 5 年后有一笔刚性支出</text>
    <text x="48" y="376" fill="#cbd5e1" font-size="11.5">• 优点：到期日精准免疫价格波动</text>
    <text x="48" y="394" fill="#94a3b8" font-size="11">• 缺点：对单一期限利率拐点敏感</text>

    <rect x="337" y="178" width="286" height="230" rx="12" fill="#0f172a" stroke="#10b981" stroke-width="1.6"/>
    <text x="480" y="204" text-anchor="middle" fill="#34d399" font-size="14" font-weight="700">2. 阶梯策略（Ladder）★省心</text>
    <text x="480" y="224" text-anchor="middle" fill="#94a3b8" font-size="11.5">1Y / 2Y / 3Y / 5Y / 7Y 等权铺开</text>
    <!-- Bar visual -->
    <rect x="372" y="260" width="32" height="50" rx="4" fill="#10b981"/>
    <rect x="414" y="260" width="32" height="50" rx="4" fill="#10b981"/>
    <rect x="456" y="260" width="32" height="50" rx="4" fill="#10b981"/>
    <rect x="498" y="260" width="32" height="50" rx="4" fill="#10b981"/>
    <rect x="540" y="260" width="32" height="50" rx="4" fill="#10b981"/>
    <text x="480" y="328" text-anchor="middle" fill="#6ee7b7" font-size="11">1Y    2Y    3Y    5Y    7Y</text>
    <text x="353" y="356" fill="#e2e8f0" font-size="11.5">• 适合：不想猜利率方向的个人投资者</text>
    <text x="353" y="376" fill="#cbd5e1" font-size="11.5">• 优点：每年均有到期现金流滚动再投</text>
    <text x="353" y="394" fill="#6ee7b7" font-size="11">• 自动平滑加息/降息再投资风险</text>

    <rect x="642" y="178" width="286" height="230" rx="12" fill="#0f172a" stroke="#fbbf24" stroke-width="1.5"/>
    <text x="785" y="204" text-anchor="middle" fill="#fbbf24" font-size="14" font-weight="700">3. 哑铃策略（Barbell）★进攻</text>
    <text x="785" y="224" text-anchor="middle" fill="#94a3b8" font-size="11.5">重仓极短端现金 + 配置长端利率债</text>
    <!-- Bar visual -->
    <rect x="676" y="242" width="44" height="68" rx="4" fill="#fbbf24"/>
    <rect x="734" y="298" width="26" height="12" rx="3" fill="#334155"/>
    <rect x="772" y="298" width="26" height="12" rx="3" fill="#334155"/>
    <rect x="810" y="298" width="26" height="12" rx="3" fill="#334155"/>
    <rect x="848" y="248" width="44" height="62" rx="4" fill="#fbbf24"/>
    <text x="785" y="328" text-anchor="middle" fill="#fde68a" font-size="11">货基/短债     中端留空     10Y–30Y</text>
    <text x="658" y="356" fill="#e2e8f0" font-size="11.5">• 适合：高凸性配置 / 对冲权益衰退</text>
    <text x="658" y="376" fill="#cbd5e1" font-size="11.5">• 短端保流动性随时抄底，长端吃资本利得</text>
    <text x="658" y="394" fill="#94a3b8" font-size="11">• 严防纯债基金“下沉信用/偷配转债”陷阱</text>""",
    )

    # 11. 宽基指数与ETF实操选型指南
    svgs["etf-selection-map.svg"] = svg_wrap(
        "中美港六大宽基指数内核坐标与 ETF 实操避坑五道防线",
        "买宽基不是买代码，而是买背后一篮子行业的盈利引擎；同时避开 QDII 高溢价、杠杆损耗与高费率陷阱",
        """    <!-- Left: 2D Style Map -->
    <rect x="32" y="76" width="510" height="332" rx="12" fill="#0f172a" stroke="#1e293b"/>
    <text x="50" y="102" fill="#f8fafc" font-size="14" font-weight="700">全球核心宽基指数风险—成长象限地图</text>
    <line x1="76" y1="244" x2="516" y2="244" stroke="#334155" stroke-width="1.3" stroke-dasharray="5,4"/>
    <line x1="296" y1="118" x2="296" y2="372" stroke="#334155" stroke-width="1.3" stroke-dasharray="5,4"/>
    <text x="296" y="132" text-anchor="middle" fill="#34d399" font-size="11" font-weight="600">↑ 科技成长 / 盈利弹性高</text>
    <text x="296" y="388" text-anchor="middle" fill="#fbbf24" font-size="11" font-weight="600">↓ 红利价值 / 现金流防守</text>
    <text x="80" y="238" fill="#94a3b8" font-size="11">← 本土 A 股定价</text>
    <text x="512" y="256" text-anchor="end" fill="#94a3b8" font-size="10.5">离岸/美元定价 →</text>

    <!-- Index Pills -->
    <rect x="366" y="140" width="136" height="44" rx="10" fill="#172554" stroke="#38bdf8"/>
    <text x="434" y="160" text-anchor="middle" fill="#e0f2fe" font-size="12.5" font-weight="700">纳斯达克 100</text>
    <text x="434" y="176" text-anchor="middle" fill="#7dd3fc" font-size="10.5">全球科技垄断+回购引擎</text>

    <rect x="348" y="194" width="128" height="40" rx="10" fill="#0d221c" stroke="#10b981"/>
    <text x="412" y="212" text-anchor="middle" fill="#d1fae5" font-size="12.5" font-weight="700">标普 500</text>
    <text x="412" y="227" text-anchor="middle" fill="#6ee7b7" font-size="10.5">全球均衡复利压舱石</text>

    <rect x="332" y="268" width="136" height="42" rx="10" fill="#23180c" stroke="#f59e0b"/>
    <text x="400" y="287" text-anchor="middle" fill="#fde68a" font-size="12.5" font-weight="700">恒生科技</text>
    <text x="400" y="303" text-anchor="middle" fill="#fbbf24" font-size="10.5">高波动离岸互联网波段</text>

    <rect x="100" y="156" width="144" height="42" rx="10" fill="#1e1b2e" stroke="#a855f7"/>
    <text x="172" y="175" text-anchor="middle" fill="#f3e8ff" font-size="12.5" font-weight="700">科创50 / 创业板</text>
    <text x="172" y="191" text-anchor="middle" fill="#c084fc" font-size="10.5">硬科技高 Beta 景气先锋</text>

    <rect x="116" y="254" width="146" height="44" rx="10" fill="#0f2922" stroke="#34d399"/>
    <text x="189" y="274" text-anchor="middle" fill="#ecfdf5" font-size="12.5" font-weight="700">中证 A500 / 沪深 300</text>
    <text x="189" y="290" text-anchor="middle" fill="#6ee7b7" font-size="10.5">A 股核心资产（A500更均衡）</text>

    <rect x="110" y="314" width="146" height="44" rx="10" fill="#1e1b10" stroke="#fbbf24"/>
    <text x="183" y="334" text-anchor="middle" fill="#fef3c7" font-size="12.5" font-weight="700">中证红利 / 红利低波</text>
    <text x="183" y="350" text-anchor="middle" fill="#fcd34d" font-size="10.5">现金流吃息 + 熊市防摔垫</text>

    <!-- Right: 5 Traps -->
    <rect x="560" y="76" width="368" height="332" rx="12" fill="#0f172a" stroke="#ef4444" stroke-width="1.4"/>
    <text x="578" y="102" fill="#f87171" font-size="14" font-weight="700">ETF 实操五大必避深坑（查完再下单）</text>

    <rect x="578" y="118" width="332" height="48" rx="8" fill="#2b1215" stroke="#ef4444" stroke-opacity="0.5"/>
    <text x="590" y="138" fill="#fca5a5" font-size="12" font-weight="700">坑 1：场内 QDII 高溢价接盘</text>
    <text x="590" y="156" fill="#cbd5e1" font-size="11">溢价超 3%–5% 坚决不追，外汇额度一放开直接闷杀</text>

    <rect x="578" y="174" width="332" height="48" rx="8" fill="#1e1b10" stroke="#f59e0b" stroke-opacity="0.5"/>
    <text x="590" y="194" fill="#fcd34d" font-size="12" font-weight="700">坑 2：长拿 2x/3x 杠杆 ETF（如 TQQQ）</text>
    <text x="590" y="212" fill="#cbd5e1" font-size="11">日度再平衡带来 k² 波动率磨损，震荡市指数平盘也大亏</text>

    <rect x="578" y="230" width="332" height="48" rx="8" fill="#111827" stroke="#334155"/>
    <text x="590" y="250" fill="#e2e8f0" font-size="12" font-weight="700">坑 3：忽略规模与日均成交额（迷你清盘基）</text>
    <text x="590" y="268" fill="#94a3b8" font-size="11">优先选规模 &gt;10 亿、日均成交 &gt;5000 万、费率 0.15% 龙头</text>

    <rect x="578" y="286" width="332" height="48" rx="8" fill="#111827" stroke="#334155"/>
    <text x="590" y="306" fill="#e2e8f0" font-size="12" font-weight="700">坑 4：追高窄赛道主题 ETF（见顶才发行）</text>
    <text x="590" y="324" fill="#94a3b8" font-size="11">高波动行业 ETF 需按产能周期与景气度波段，不宜无脑定投</text>

    <rect x="578" y="342" width="332" height="48" rx="8" fill="#0d221c" stroke="#10b981" stroke-opacity="0.6"/>
    <text x="590" y="362" fill="#34d399" font-size="12" font-weight="700">坑 5：忽略分红与费率长期复利侵蚀</text>
    <text x="590" y="380" fill="#cbd5e1" font-size="11">同类宽基尽量选 0.15% 管理费 + 0.05% 托管费最低档</text>""",
    )

    # 12. 大宗商品价格驱动与投资框架
    svgs["commodity-cost-curve.svg"] = svg_wrap(
        "大宗商品定价双铁律：全球成本曲线硬底 × 期货期限结构（升贴水展期）",
        "商品没有复利内生增长，赚的是「供给刚性错配」与「贴水展期」的钱；看懂成本曲线 90 分位线才能精准抄底",
        """    <!-- Left: Global Cost Curve -->
    <rect x="32" y="76" width="460" height="332" rx="12" fill="#0f172a" stroke="#1e293b"/>
    <text x="50" y="102" fill="#fbbf24" font-size="14" font-weight="700">铁律 A：全球供给现金成本曲线（阶梯出清机制）</text>
    <line x1="72" y1="336" x2="466" y2="336" stroke="#475569" stroke-width="1.5"/>
    <line x1="72" y1="126" x2="72" y2="336" stroke="#475569" stroke-width="1.5"/>
    <text x="466" y="354" text-anchor="end" fill="#94a3b8" font-size="11">累计全球产能百分位 →</text>

    <!-- Cost Step Bars -->
    <rect x="82" y="286" width="84" height="50" fill="#10b981" fill-opacity="0.7"/>
    <text x="124" y="316" text-anchor="middle" fill="#ecfdf5" font-size="11" font-weight="700">低成本矿</text>
    <rect x="168" y="256" width="96" height="80" fill="#38bdf8" fill-opacity="0.65"/>
    <text x="216" y="300" text-anchor="middle" fill="#e0f2fe" font-size="11" font-weight="700">中位产能</text>
    <rect x="266" y="218" width="94" height="118" fill="#f59e0b" fill-opacity="0.65"/>
    <text x="313" y="282" text-anchor="middle" fill="#fef3c7" font-size="11" font-weight="700">次边际产能</text>
    <rect x="362" y="158" width="84" height="178" fill="#ef4444" fill-opacity="0.65"/>
    <text x="404" y="252" text-anchor="middle" fill="#fee2e2" font-size="11" font-weight="700">90分位边际</text>

    <!-- Market Price Floor Line -->
    <line x1="72" y1="214" x2="462" y2="214" stroke="#34d399" stroke-width="2" stroke-dasharray="6,4"/>
    <text x="78" y="206" fill="#34d399" font-size="11.5" font-weight="700">市场跌破高成本产能现金成本 → 停产减产 → 构筑硬底</text>

    <rect x="52" y="364" width="420" height="34" rx="6" fill="#1e293b"/>
    <text x="262" y="385" text-anchor="middle" fill="#cbd5e1" font-size="11.5">实战选股：行业亏现金流时买“最左侧低成本龙头”，享受出清后暴利</text>

    <!-- Right: Backwardation vs Contango -->
    <rect x="510" y="76" width="418" height="332" rx="12" fill="#0f172a" stroke="#1e293b"/>
    <text x="528" y="102" fill="#38bdf8" font-size="14" font-weight="700">铁律 B：期货期限结构与展期收益/损耗陷阱</text>

    <!-- Backwardation -->
    <rect x="528" y="118" width="382" height="126" rx="10" fill="#0d221c" stroke="#10b981"/>
    <text x="544" y="142" fill="#34d399" font-size="13" font-weight="700">🟢 现货升水 / 期货贴水（Backwardation）</text>
    <polyline fill="none" stroke="#34d399" stroke-width="3" points="552,164 630,174 710,188 790,202"/>
    <text x="802" y="205" fill="#6ee7b7" font-size="11">近高远低</text>
    <text x="544" y="226" fill="#cbd5e1" font-size="11.5">库存极低、现货紧缺；每次换月卖高买低 → 额外赚正展期收益！</text>

    <!-- Contango -->
    <rect x="528" y="260" width="382" height="132" rx="10" fill="#2b1215" stroke="#ef4444"/>
    <text x="544" y="284" fill="#f87171" font-size="13" font-weight="700">🔴 期货升水（Contango）— 商品 ETF 隐形绞肉机</text>
    <polyline fill="none" stroke="#f87171" stroke-width="3" points="552,334 630,324 710,310 790,296"/>
    <text x="802" y="299" fill="#fca5a5" font-size="11">近低远高</text>
    <text x="544" y="356" fill="#e2e8f0" font-size="11.5">库存过剩 + 仓储利息成本；每次换月被迫“卖便宜近月、买昂贵远月”</text>
    <text x="544" y="376" fill="#fca5a5" font-size="11.5" font-weight="600">2020 原油负油价期：原油现货反弹 50%，升水型原油基金反亏钱！</text>""",
    )

    # 13. 黄金价格驱动因素与配置框架
    svgs["gold-pricing-anchors.svg"] = svg_wrap(
        "黄金定价双框架：10Y TIPS 实际利率（传统锚）vs 全球央行购金（2022 后新锚）",
        "黄金本身不生息，其定价本质是“持有黄金的机会成本（美债实际利率）”与“法币/主权信用对冲需求”的动态博弈",
        """    <!-- Left: Traditional Anchor -->
    <rect x="32" y="76" width="430" height="218" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="50" y="102" fill="#38bdf8" font-size="14" font-weight="700">传统定价锚（2006–2021 高度负相关）</text>
    <text x="50" y="126" fill="#f8fafc" font-size="13" font-weight="600">10Y TIPS 实际利率 ↓  ⟹  黄金价格 ↑</text>
    <text x="50" y="152" fill="#cbd5e1" font-size="12">• 实际利率 = 名义美债利率 − 通胀预期</text>
    <text x="50" y="174" fill="#cbd5e1" font-size="12">• 实际利率越高，持有零息黄金的机会成本越大</text>
    <text x="50" y="196" fill="#cbd5e1" font-size="12">• 主力边际买家：欧美黄金 ETF（GLD）金融配置盘</text>
    <rect x="50" y="216" width="394" height="62" rx="8" fill="#172033" stroke="#334155"/>
    <text x="64" y="238" fill="#7dd3fc" font-size="11.5" font-weight="700">历史大背离警醒（2022–2025）</text>
    <text x="64" y="258" fill="#cbd5e1" font-size="11">10Y TIPS 从 −1% 暴涨至 +2.2%+，按旧模型金价应腰斩至 $1,100，</text>
    <text x="64" y="272" fill="#fbbf24" font-size="11" font-weight="600">但黄金反而创下历史新高 → 必须引入右侧「新锚」！</text>

    <!-- Right: New Structural Anchor -->
    <rect x="488" y="76" width="440" height="218" rx="12" fill="#1e1b10" stroke="#fbbf24" stroke-width="1.6"/>
    <text x="506" y="102" fill="#fbbf24" font-size="14" font-weight="700">2022 后结构性新锚（主权信用与去美元化）</text>
    <text x="506" y="126" fill="#fef3c7" font-size="13" font-weight="600">全球央行连续年购金 &gt;1,000 吨 + 美国债务赤字</text>
    <text x="506" y="152" fill="#e2e8f0" font-size="12">• 俄乌冲突后冻结外汇储备 → 央行视黄金为“无对手盘风险资产”</text>
    <text x="506" y="174" fill="#e2e8f0" font-size="12">• 美国财政主导与巨额债务赤字削弱长端美债信用锚</text>
    <text x="506" y="196" fill="#e2e8f0" font-size="12">• 新兴市场居民避险与人民币计价黄金额外含汇率缓冲</text>
    <rect x="506" y="216" width="404" height="62" rx="8" fill="#291f0d" stroke="#f59e0b"/>
    <text x="520" y="238" fill="#fcd34d" font-size="11.5" font-weight="700">双锚共振法则</text>
    <text x="520" y="258" fill="#e2e8f0" font-size="11">• 央行购金托底长趋势；实际利率与美元波动制造阶段性 10%–20% 回调</text>
    <text x="520" y="272" fill="#34d399" font-size="11" font-weight="600">• 两者同向（央行续买 + 美联储真降息）= 最强主升浪</text>

    <!-- Bottom Allocation Discipline -->
    <rect x="32" y="314" width="896" height="96" rx="12" fill="#0d221c" stroke="#10b981" stroke-width="1.5"/>
    <text x="52" y="340" fill="#34d399" font-size="14" font-weight="700">个人投资者黄金实战三步纪律（绝不重仓赌顶底、也绝不买高溢价首饰金）</text>
    <text x="52" y="366" fill="#e2e8f0" font-size="12">① 定比例（总资产 5%–15% 战略压舱石） → ② 选低费率工具（国内黄金 ETF 0.15%–0.5% / 银行积存金） → ③ 回调分批 + 年度再平衡</text>
    <text x="52" y="390" fill="#94a3b8" font-size="11.5">提示：黄金矿业股 ≠ 黄金（含股市 Beta、矿难、成本通胀与增发摊薄风险），配置避险底仓请优先用现货黄金 ETF</text>""",
    )

    return svgs


def build_batch_3_5() -> dict[str, str]:
    svgs: dict[str, str] = {}

    # 14. 基本面选股与商业分析框架
    svgs["fundamental-five-layers.svg"] = svg_wrap(
        "基本面选股五层漏斗与 ROIC > WACC 价值创造核心引擎",
        "90% 的平庸公司在第一至三层就应被直接淘汰；只有满足 ROIC > WACC 的增长才能真正创造股东自由现金流",
        """    <!-- Left: 5-Layer Funnel -->
    <rect x="32" y="76" width="468" height="332" rx="12" fill="#0f172a" stroke="#1e293b"/>
    <text x="50" y="102" fill="#38bdf8" font-size="14" font-weight="700">五层基本面选股过滤漏斗（层层一票否决）</text>

    <rect x="52" y="118" width="428" height="44" rx="8" fill="#172554" stroke="#38bdf8"/>
    <text x="266" y="138" text-anchor="middle" fill="#e0f2fe" font-size="12.5" font-weight="700">第 1 层：商业模式与单位经济（毛利 · 复购 · 现金转化周期）</text>
    <text x="266" y="155" text-anchor="middle" fill="#93c5fd" font-size="11">淘汰：苦生意、靠垫资垫货、重资本永续烧钱无壁垒行业</text>

    <rect x="74" y="172" width="384" height="44" rx="8" fill="#1e1b2e" stroke="#a855f7"/>
    <text x="266" y="192" text-anchor="middle" fill="#f3e8ff" font-size="12.5" font-weight="700">第 2 层：结构性护城河与再投资坡道（ROIC 持久性）</text>
    <text x="266" y="209" text-anchor="middle" fill="#d8b4fe" font-size="11">淘汰：仅靠周期景气或短期风口、竞争者可轻易复制的公司</text>

    <rect x="96" y="226" width="340" height="44" rx="8" fill="#1e1b10" stroke="#f59e0b"/>
    <text x="266" y="246" text-anchor="middle" fill="#fef3c7" font-size="12.5" font-weight="700">第 3 层：财务质量与八大排雷（真现金 vs 纸面富贵）</text>
    <text x="266" y="263" text-anchor="middle" fill="#fde68a" font-size="11">淘汰：净现比长期 &lt;0.8、存贷双高、高商誉、非标审计</text>

    <rect x="118" y="280" width="296" height="44" rx="8" fill="#0f2922" stroke="#10b981"/>
    <text x="266" y="300" text-anchor="middle" fill="#d1fae5" font-size="12.5" font-weight="700">第 4 层：公司治理与资本配置（分红/回购/激励）</text>
    <text x="266" y="317" text-anchor="middle" fill="#6ee7b7" font-size="11">淘汰：利益输送、跨界盲目并购、长期只圈钱不分红</text>

    <rect x="140" y="334" width="252" height="48" rx="8" fill="#064e3b" stroke="#34d399" stroke-width="1.8"/>
    <text x="266" y="356" text-anchor="middle" fill="#ecfdf5" font-size="13" font-weight="800">第 5 层：反向估值 &amp; 安全边际</text>
    <text x="266" y="374" text-anchor="middle" fill="#a7f3d0" font-size="11">好公司 ≠ 好价格，买在隐含增速合理低位</text>

    <!-- Right: ROIC vs WACC Comparison -->
    <rect x="518" y="76" width="410" height="332" rx="12" fill="#0f172a" stroke="#1e293b"/>
    <text x="536" y="102" fill="#34d399" font-size="14" font-weight="700">ROIC vs WACC：同样增长 20%，为何结局天壤之别？</text>
    <text x="536" y="122" fill="#94a3b8" font-size="11.5">假设两家公司当年均赚 100 万税后营业利润，目标明年多赚 20 万</text>

    <rect x="536" y="138" width="374" height="114" rx="10" fill="#0d221c" stroke="#10b981"/>
    <text x="552" y="162" fill="#34d399" font-size="13.5" font-weight="700">🟢 复利机器（ROIC = 25% &gt; WACC 10%）</text>
    <text x="552" y="186" fill="#e2e8f0" font-size="12">• 新增 20 万利润需再投资：20 ÷ 25% = 80 万元</text>
    <text x="552" y="208" fill="#6ee7b7" font-size="12.5" font-weight="700">• 剩余自由现金流：100 − 80 = +20 万元（可分红回购）</text>
    <text x="552" y="232" fill="#94a3b8" font-size="11.5">越增长越有钱 → 资本市场自然给予更高估值溢价</text>

    <rect x="536" y="268" width="374" height="120" rx="10" fill="#2b1215" stroke="#ef4444"/>
    <text x="552" y="292" fill="#f87171" font-size="13.5" font-weight="700">🔴 价值毁灭者（ROIC = 8% &lt; WACC 10%）</text>
    <text x="552" y="316" fill="#e2e8f0" font-size="12">• 新增 20 万利润需再投资：20 ÷ 8% = 250 万元</text>
    <text x="552" y="338" fill="#fca5a5" font-size="11.5" font-weight="700">• 自由现金流缺口：100 − 250 = −150 万元（靠增发借债）</text>
    <text x="552" y="362" fill="#cbd5e1" font-size="11.5">营收规模越做越大，老股东每股价值却越摊越薄！</text>""",
    )

    # 15. 企业护城河评估与动态跟踪
    svgs["moat-five-pillars.svg"] = svg_wrap(
        "企业护城河五大结构性支柱 vs 五大最常见「伪护城河」陷阱",
        "护城河的唯一客观检验标准：能否长期维持超越资本成本的高 ROIC，并在同行疯狂模仿下依然守住超额利润",
        """    <!-- Left: 5 True Moats -->
    <rect x="32" y="76" width="456" height="332" rx="12" fill="#0d221c" stroke="#10b981" stroke-width="1.5"/>
    <text x="50" y="102" fill="#34d399" font-size="14.5" font-weight="700">✅ 五类经得起时间检验的真护城河</text>

    <rect x="50" y="118" width="420" height="48" rx="8" fill="#0f172a" stroke="#10b981" stroke-opacity="0.5"/>
    <text x="64" y="138" fill="#6ee7b7" font-size="12.5" font-weight="700">1. 网络效应（最宽）</text>
    <text x="64" y="156" fill="#cbd5e1" font-size="11.5">用户越多对每个用户价值越大（微信、Visa、交易所）</text>

    <rect x="50" y="174" width="420" height="48" rx="8" fill="#0f172a" stroke="#10b981" stroke-opacity="0.5"/>
    <text x="64" y="194" fill="#6ee7b7" font-size="12.5" font-weight="700">2. 高转换成本（最稳）</text>
    <text x="64" y="212" fill="#cbd5e1" font-size="11.5">替换供应商面临巨额学习/停机/数据迁移风险（ERP、工控、医疗设备）</text>

    <rect x="50" y="230" width="420" height="48" rx="8" fill="#0f172a" stroke="#10b981" stroke-opacity="0.5"/>
    <text x="64" y="250" fill="#6ee7b7" font-size="12.5" font-weight="700">3. 无形资产（品牌溢价 / 专利 / 特许牌照）</text>
    <text x="64" y="268" fill="#cbd5e1" font-size="11.5">检验标准：能否真正提价且销量不掉（真品牌 ≠ 仅仅知名度高）</text>

    <rect x="50" y="286" width="420" height="48" rx="8" fill="#0f172a" stroke="#10b981" stroke-opacity="0.5"/>
    <text x="64" y="306" fill="#6ee7b7" font-size="12.5" font-weight="700">4. 结构性成本优势</text>
    <text x="64" y="324" fill="#cbd5e1" font-size="11.5">独特资源禀赋/极致流程密度（大型水电、低成本矿山、极致履约网）</text>

    <rect x="50" y="342" width="420" height="48" rx="8" fill="#0f172a" stroke="#10b981" stroke-opacity="0.5"/>
    <text x="64" y="362" fill="#6ee7b7" font-size="12.5" font-weight="700">5. 有效规模（自然垄断）</text>
    <text x="64" y="380" fill="#cbd5e1" font-size="11.5">细分市场容量有限，第二家硬挤进来大家一起亏钱（港口、铁路、核电）</text>

    <!-- Right: 5 Fake Moats -->
    <rect x="504" y="76" width="424" height="332" rx="12" fill="#2b1215" stroke="#ef4444" stroke-width="1.5"/>
    <text x="522" y="102" fill="#f87171" font-size="14.5" font-weight="700">❌ 五大最容易让人高位接盘的「伪护城河」</text>

    <rect x="522" y="118" width="388" height="48" rx="8" fill="#0f172a" stroke="#ef4444" stroke-opacity="0.5"/>
    <text x="536" y="138" fill="#fca5a5" font-size="12.5" font-weight="700">伪 1：一时爆款产品（无复购壁垒）</text>
    <text x="536" y="156" fill="#cbd5e1" font-size="11.5">网红消费/单一爆款游戏，生命周期短、极易被新潮流颠覆</text>

    <rect x="522" y="174" width="388" height="48" rx="8" fill="#0f172a" stroke="#ef4444" stroke-opacity="0.5"/>
    <text x="536" y="194" fill="#fca5a5" font-size="12.5" font-weight="700">伪 2：高市场份额 ≠ 护城河</text>
    <text x="536" y="212" fill="#cbd5e1" font-size="11.5">诺基亚、航空、光伏组件龙头份额再高，技术迭代/价格战照样巨亏</text>

    <rect x="522" y="230" width="388" height="48" rx="8" fill="#0f172a" stroke="#ef4444" stroke-opacity="0.5"/>
    <text x="536" y="250" fill="#fca5a5" font-size="12.5" font-weight="700">伪 3：没有定价权的“纯知名度”</text>
    <text x="536" y="268" fill="#cbd5e1" font-size="11.5">人人都知道但一涨价消费者就换竞品，只是花钱砸出来的广告费</text>

    <rect x="522" y="286" width="388" height="48" rx="8" fill="#0f172a" stroke="#ef4444" stroke-opacity="0.5"/>
    <text x="536" y="306" fill="#fca5a5" font-size="12.5" font-weight="700">伪 4：依赖单一明星 CEO 个人魅力</text>
    <text x="536" y="324" fill="#cbd5e1" font-size="11.5">能力绑在个人而非组织制度与资产上，高管离任即价值蒸发</text>

    <rect x="522" y="342" width="388" height="48" rx="8" fill="#0f172a" stroke="#ef4444" stroke-opacity="0.5"/>
    <text x="536" y="362" fill="#fca5a5" font-size="12.5" font-weight="700">伪 5：靠烧补贴/并购堆出来的高增速</text>
    <text x="536" y="380" fill="#cbd5e1" font-size="11.5">补贴一停用户就跑；含商誉 ROIC 极低，并购商誉迟早暴雷减值</text>""",
    )

    # 16. 年报快速阅读与财务排雷指南
    svgs["annual-report-redflags.svg"] = svg_wrap(
        "年报 15 分钟速读地图 × 八大财务排雷红灯红线全景图",
        "先排雷、后研究：按「审计意见 → 现金流含金量 → 资产负债表藏雷点 → 附注关联交易」四步过滤 80% 财务雷",
        """    <!-- 8 Red-Flag Cards in 2x4 Grid -->
    <rect x="32" y="76" width="214" height="126" rx="10" fill="#2b1215" stroke="#ef4444" stroke-width="1.5"/>
    <text x="46" y="100" fill="#f87171" font-size="13" font-weight="700">1. 审计意见（一票否决）</text>
    <text x="46" y="124" fill="#fca5a5" font-size="12" font-weight="700">红灯：任何非标意见</text>
    <text x="46" y="146" fill="#cbd5e1" font-size="11">保留/否定/无法表示直接拉黑；</text>
    <text x="46" y="164" fill="#cbd5e1" font-size="11">临近年报突击换小所高度警惕</text>
    <text x="46" y="186" fill="#94a3b8" font-size="10.5">查：年报「审计报告」首页</text>

    <rect x="259" y="76" width="214" height="126" rx="10" fill="#0f172a" stroke="#f59e0b" stroke-width="1.4"/>
    <text x="273" y="100" fill="#fbbf24" font-size="13" font-weight="700">2. 营收收现比</text>
    <text x="273" y="124" fill="#fde68a" font-size="12" font-weight="700">红灯：远低于含税基准</text>
    <text x="273" y="146" fill="#cbd5e1" font-size="11">销售收现 ÷ 营收（制造基准 1.13）</text>
    <text x="273" y="164" fill="#cbd5e1" font-size="11">长期 &lt;0.90 警惕压货赊销假收入</text>
    <text x="273" y="186" fill="#94a3b8" font-size="10.5">查：现金流量表 + 利润表</text>

    <rect x="486" y="76" width="214" height="126" rx="10" fill="#0f172a" stroke="#f59e0b" stroke-width="1.4"/>
    <text x="500" y="100" fill="#fbbf24" font-size="13" font-weight="700">3. 净现比（OCF/净利）</text>
    <text x="500" y="124" fill="#fde68a" font-size="12" font-weight="700">红灯：3年累计 &lt; 0.7</text>
    <text x="500" y="146" fill="#cbd5e1" font-size="11">赚的利润没变成真现金进账，</text>
    <text x="500" y="164" fill="#cbd5e1" font-size="11">而是堆在应收账款或存货里</text>
    <text x="500" y="186" fill="#94a3b8" font-size="10.5">健康标杆：连续多年 ≥ 1.0</text>

    <rect x="713" y="76" width="215" height="126" rx="10" fill="#0f172a" stroke="#38bdf8" stroke-width="1.4"/>
    <text x="727" y="100" fill="#38bdf8" font-size="13" font-weight="700">4. 扣非含金量</text>
    <text x="727" y="124" fill="#7dd3fc" font-size="12" font-weight="700">红灯：扣非/净利 &lt; 60%</text>
    <text x="727" y="146" fill="#cbd5e1" font-size="11">剔除政府补助、卖房卖股权、</text>
    <text x="727" y="164" fill="#cbd5e1" font-size="11">公允价值变动后的真实主业盈利</text>
    <text x="727" y="186" fill="#94a3b8" font-size="10.5">估值务必以扣非净利为准</text>

    <rect x="32" y="216" width="214" height="126" rx="10" fill="#2b1215" stroke="#ef4444" stroke-width="1.6"/>
    <text x="46" y="240" fill="#f87171" font-size="13" font-weight="700">5. 存贷双高（头号大雷）</text>
    <text x="46" y="264" fill="#fca5a5" font-size="12" font-weight="700">红灯：存款利率 &lt; 1%</text>
    <text x="46" y="286" fill="#cbd5e1" font-size="11">账面百亿现金却高息(5%+)借债，</text>
    <text x="46" y="304" fill="#cbd5e1" font-size="11">康美/康得新经典造假核爆信号</text>
    <text x="46" y="326" fill="#94a3b8" font-size="10.5">算：利息收入÷货币资金</text>

    <rect x="259" y="216" width="214" height="126" rx="10" fill="#0f172a" stroke="#a855f7" stroke-width="1.4"/>
    <text x="273" y="240" fill="#c084fc" font-size="13" font-weight="700">6. 商誉占净资产</text>
    <text x="273" y="264" fill="#e9d5ff" font-size="12" font-weight="700">红灯：商誉 / 净资产 ≥ 30%</text>
    <text x="273" y="286" fill="#cbd5e1" font-size="11">跨界高溢价并购留下的定时炸弹，</text>
    <text x="273" y="304" fill="#cbd5e1" font-size="11">业绩对赌一过极易巨额减值洗澡</text>
    <text x="273" y="326" fill="#94a3b8" font-size="10.5">2018 A股商誉减值血洗教训</text>

    <rect x="486" y="216" width="214" height="126" rx="10" fill="#0f172a" stroke="#f59e0b" stroke-width="1.4"/>
    <text x="500" y="240" fill="#fbbf24" font-size="13" font-weight="700">7. 应收增速 − 营收增速</text>
    <text x="500" y="264" fill="#fde68a" font-size="12" font-weight="700">红灯：差值 &gt; +20 pct</text>
    <text x="500" y="286" fill="#cbd5e1" font-size="11">靠放宽账期给下游打白条冲营收，</text>
    <text x="500" y="304" fill="#cbd5e1" font-size="11">同步核查 1 年以上长账龄坏账</text>
    <text x="500" y="326" fill="#94a3b8" font-size="10.5">结合行业回款季节性交叉验证</text>

    <rect x="713" y="216" width="215" height="126" rx="10" fill="#0f172a" stroke="#10b981" stroke-width="1.4"/>
    <text x="727" y="240" fill="#34d399" font-size="13" font-weight="700">8. 在建工程 &amp; 研发资本化</text>
    <text x="727" y="264" fill="#6ee7b7" font-size="12" font-weight="700">红灯：占比≥60% / ≥40%</text>
    <text x="727" y="286" fill="#cbd5e1" font-size="11">常年不转固藏折旧/利益输送；</text>
    <text x="727" y="304" fill="#cbd5e1" font-size="11">高研发资本化把费用藏进无形资产</text>
    <text x="727" y="326" fill="#94a3b8" font-size="10.5">对照保守龙头费用化政策</text>

    <!-- Bottom Action Bar -->
    <rect x="32" y="358" width="896" height="54" rx="10" fill="#0d221c" stroke="#10b981"/>
    <text x="480" y="382" text-anchor="middle" fill="#34d399" font-size="13" font-weight="700">实操工具：本页下方已内嵌交互式「八大财务排雷体检器」，或运行 python3 scripts/quant/financial_redflag_cli.py --demo 一键体检</text>
    <text x="480" y="401" text-anchor="middle" fill="#94a3b8" font-size="11">注：银行/保险/地产等金融与特殊行业有专属会计科目，详见《实战解剖 4：银行股 PB-ROE 与不良率排雷》</text>""",
    )

    # 17. A股周期股、红利股与科技成长股的差异化实战打法
    svgs["three-stock-species.svg"] = svg_wrap(
        "A 股三大核心物种差异化打法：红利股 · 周期股 · 科技成长股",
        "投资中最致命的错误是“拿红利的 PE 尺子否定科技、拿成长的增速逻辑去追周期顶”——不同物种必须用不同估值锚",
        """    <!-- Col 1: Dividend -->
    <rect x="32" y="76" width="286" height="332" rx="12" fill="#0d221c" stroke="#10b981" stroke-width="1.6"/>
    <text x="175" y="104" text-anchor="middle" fill="#34d399" font-size="15.5" font-weight="800">🛡️ 物种 1：红利价值股</text>
    <text x="175" y="124" text-anchor="middle" fill="#a7f3d0" font-size="11.5">代表：大型水电 · 高速 · 运营商 · 四大行</text>
    <line x1="50" y1="138" x2="300" y2="138" stroke="#10b981" stroke-opacity="0.35"/>
    <text x="48" y="162" fill="#f8fafc" font-size="12" font-weight="700">核心估值锚：</text>
    <text x="48" y="182" fill="#6ee7b7" font-size="12">自由现金流覆盖的股息率 vs 10Y 国债</text>
    <text x="48" y="210" fill="#f8fafc" font-size="12" font-weight="700">买点与卖点：</text>
    <text x="48" y="230" fill="#cbd5e1" font-size="11.5">• 买：税后股息比 10Y 国债高 300bp+</text>
    <text x="48" y="250" fill="#cbd5e1" font-size="11.5">• 卖：股息跌破 3% 或资本开支大增</text>
    <text x="48" y="278" fill="#f87171" font-size="12" font-weight="700">头号死穴（必防）：</text>
    <text x="48" y="298" fill="#fca5a5" font-size="11.5">把周期顶峰的「伪高股息」（如 2022 集运</text>
    <text x="48" y="316" fill="#fca5a5" font-size="11.5">名义 20% 息）当永续红利接盘！</text>
    <rect x="48" y="338" width="254" height="52" rx="8" fill="#064e3b" fill-opacity="0.5"/>
    <text x="175" y="360" text-anchor="middle" fill="#ecfdf5" font-size="11.5" font-weight="700">底线：FCF ≥ 分红总额 + 稳定分红率</text>
    <text x="175" y="378" text-anchor="middle" fill="#a7f3d0" font-size="11">熊市防摔垫 · 降息周期核心底仓</text>

    <!-- Col 2: Cyclical -->
    <rect x="337" y="76" width="286" height="332" rx="12" fill="#1e1b10" stroke="#f59e0b" stroke-width="1.6"/>
    <text x="480" y="104" text-anchor="middle" fill="#fbbf24" font-size="15.5" font-weight="800">⚙️ 物种 2：强周期 / 制造股</text>
    <text x="480" y="124" text-anchor="middle" fill="#fde68a" font-size="11.5">代表：有色 · 化工 · 航运 · 光伏 · 生猪</text>
    <line x1="355" y1="138" x2="605" y2="138" stroke="#f59e0b" stroke-opacity="0.35"/>
    <text x="353" y="162" fill="#f8fafc" font-size="12" font-weight="700">核心估值锚（反直觉！）：</text>
    <text x="353" y="182" fill="#fcd34d" font-size="11">高 PE（甚至亏损）低 PB 买 · 低 PE 高 PB 卖</text>
    <text x="353" y="210" fill="#f8fafc" font-size="12" font-weight="700">买点与卖点：</text>
    <text x="353" y="230" fill="#cbd5e1" font-size="11.5">• 买：全行业亏现金成本、CapEx 冻结出清</text>
    <text x="353" y="250" fill="#cbd5e1" font-size="11.5">• 卖：毛利暴涨、同行疯狂扩产、PE 仅 6x</text>
    <text x="353" y="278" fill="#f87171" font-size="12" font-weight="700">头号死穴（必防）：</text>
    <text x="353" y="298" fill="#fca5a5" font-size="11.5">景气顶峰看“5倍 PE 好便宜”重仓冲入，</text>
    <text x="353" y="316" fill="#fca5a5" font-size="11.5">结果产能投放价格腰斩、套牢五年！</text>
    <rect x="353" y="338" width="254" height="52" rx="8" fill="#451a03" fill-opacity="0.5"/>
    <text x="480" y="360" text-anchor="middle" fill="#fef3c7" font-size="11.5" font-weight="700">底线：只买行业成本曲线最左侧龙头</text>
    <text x="480" y="378" text-anchor="middle" fill="#fde68a" font-size="11">紧盯高频现货价、库存与资本开支周期</text>

    <!-- Col 3: Tech Growth -->
    <rect x="642" y="76" width="286" height="332" rx="12" fill="#172033" stroke="#38bdf8" stroke-width="1.6"/>
    <text x="785" y="104" text-anchor="middle" fill="#38bdf8" font-size="15.5" font-weight="800">🚀 物种 3：科技成长股</text>
    <text x="785" y="124" text-anchor="middle" fill="#7dd3fc" font-size="11.5">代表：AI 算力 · 半导体 · 创新药 · SaaS</text>
    <line x1="660" y1="138" x2="910" y2="138" stroke="#38bdf8" stroke-opacity="0.35"/>
    <text x="658" y="162" fill="#f8fafc" font-size="12" font-weight="700">核心估值锚：</text>
    <text x="658" y="182" fill="#7dd3fc" font-size="11">渗透率 S 曲线（10%→50%）· PEG / EV-Sales</text>
    <text x="658" y="210" fill="#f8fafc" font-size="12" font-weight="700">买点与卖点：</text>
    <text x="658" y="230" fill="#cbd5e1" font-size="11.5">• 买：商业化跨越 10% 奇点、订单爆发加速</text>
    <text x="658" y="250" fill="#cbd5e1" font-size="11.5">• 卖：增速「二阶导」拐头向下 + 跌破均线</text>
    <text x="658" y="278" fill="#f87171" font-size="12" font-weight="700">头号死穴（必防）：</text>
    <text x="658" y="298" fill="#fca5a5" font-size="11.5">把主题炒作当真业绩；或增速从 60% 放缓</text>
    <text x="658" y="316" fill="#fca5a5" font-size="11.5">到 25% 仍死拿，承受 70x→25x 杀估值</text>
    <rect x="658" y="338" width="254" height="52" rx="8" fill="#172554" fill-opacity="0.7"/>
    <text x="785" y="360" text-anchor="middle" fill="#e0f2fe" font-size="11.5" font-weight="700">底线：核验现金跑道、毛利率与研发费用化</text>
    <text x="785" y="378" text-anchor="middle" fill="#93c5fd" font-size="11">宁可右侧少赚鱼尾，绝不硬扛戴维斯双杀</text>""",
    )

    # 18. 港股通与离岸中资股实战避坑指南
    svgs["hk-connect-traps.svg"] = svg_wrap(
        "港股通实战防踩坑全景：20%/28% 红利税打平线 × 四大离岸致命暗礁",
        "港股便宜往往有制度与税率定价原因：算清税后打平线，并绕开老千股、闪电配售与调出港股通流动性悬崖",
        """    <!-- Left: Dividend Tax Breakeven Bar Chart -->
    <rect x="32" y="76" width="440" height="332" rx="12" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <text x="50" y="102" fill="#34d399" font-size="14" font-weight="700">算账 1：港股通红利税 vs A/H 溢价打平线</text>
    <text x="50" y="122" fill="#94a3b8" font-size="11.5">A 股个人持股 &gt;1 年分红免税；港股通个人分红统一预扣红利税</text>

    <!-- Visual breakeven bars -->
    <text x="50" y="158" fill="#e2e8f0" font-size="12" font-weight="700">① 普通 H 股（20% 红利税）→ 打平溢价线 = +25.0%</text>
    <rect x="50" y="168" width="400" height="28" rx="6" fill="#1e293b"/>
    <rect x="50" y="168" width="220" height="28" rx="6" fill="#ef4444" fill-opacity="0.45"/>
    <rect x="270" y="168" width="180" height="28" rx="6" fill="#10b981" fill-opacity="0.45"/>
    <line x1="270" y1="162" x2="270" y2="202" stroke="#fbbf24" stroke-width="2"/>
    <text x="155" y="186" text-anchor="middle" fill="#fecaca" font-size="11" font-weight="600">AH 溢价 &lt; 25%：A 股更划算</text>
    <text x="360" y="186" text-anchor="middle" fill="#d1fae5" font-size="11" font-weight="600">&gt; 25%：H 股税后占优</text>

    <text x="50" y="232" fill="#e2e8f0" font-size="12" font-weight="700">② 部分红筹股（28% 综合税）→ 打平溢价线 = +38.9%</text>
    <rect x="50" y="242" width="400" height="28" rx="6" fill="#1e293b"/>
    <rect x="50" y="242" width="275" height="28" rx="6" fill="#ef4444" fill-opacity="0.45"/>
    <rect x="325" y="242" width="125" height="28" rx="6" fill="#10b981" fill-opacity="0.45"/>
    <line x1="325" y1="236" x2="325" y2="276" stroke="#fbbf24" stroke-width="2"/>
    <text x="185" y="260" text-anchor="middle" fill="#fecaca" font-size="11" font-weight="600">AH 溢价 &lt; 38.9%：A 股更划算</text>
    <text x="387" y="260" text-anchor="middle" fill="#d1fae5" font-size="10.5" font-weight="600">&gt;38.9% 占优</text>

    <rect x="50" y="294" width="400" height="96" rx="10" fill="#111827" stroke="#334155"/>
    <text x="66" y="318" fill="#fbbf24" font-size="12" font-weight="700">实操提示：别忘了另两项隐性账</text>
    <text x="66" y="340" fill="#cbd5e1" font-size="11.5">• 港股通参考汇率有 3% 浮动缓冲（实际按结算汇兑价扣款）</text>
    <text x="66" y="360" fill="#cbd5e1" font-size="11.5">• 港股大比例「注销式回购」（如腾讯/美团/汇丰）无红利税损耗</text>
    <text x="66" y="380" fill="#34d399" font-size="11.5">• 详见终端扫描器：scripts/quant/ah_dividend_scanner.py</text>

    <!-- Right: 4 Offshore Traps -->
    <rect x="490" y="76" width="438" height="332" rx="12" fill="#0f172a" stroke="#ef4444" stroke-width="1.5"/>
    <text x="508" y="102" fill="#f87171" font-size="14" font-weight="700">避坑 2：港股四大本土专属杀猪盘与流动性暗礁</text>

    <rect x="508" y="118" width="402" height="62" rx="8" fill="#2b1215" stroke="#ef4444" stroke-opacity="0.6"/>
    <text x="522" y="139" fill="#fca5a5" font-size="12.5" font-weight="700">暗礁 1：老千股「合股 + 大折价供股」无限抽血</text>
    <text x="522" y="159" fill="#cbd5e1" font-size="11">10 合 1 再 1 供 5 折价 60%，不参与直接被稀释归零；</text>
    <text x="522" y="174" fill="#fca5a5" font-size="11">铁律：坚决不碰市值 &lt;50 亿港元、频繁改名/供股的仙股</text>

    <rect x="508" y="188" width="402" height="62" rx="8" fill="#1e1b10" stroke="#f59e0b" stroke-opacity="0.6"/>
    <text x="522" y="209" fill="#fcd34d" font-size="12.5" font-weight="700">暗礁 2：闪电折价配售（先旧后新）一夜闷杀</text>
    <text x="522" y="229" fill="#cbd5e1" font-size="11">港股一般性授权允许董事会在盘后直接折价 10%–20% 增发新股，</text>
    <text x="522" y="244" fill="#fde68a" font-size="11">警惕现金跑道 &lt;1.5 年或大涨后突然停牌的亏损成长股</text>

    <rect x="508" y="258" width="402" height="62" rx="8" fill="#172033" stroke="#38bdf8" stroke-opacity="0.6"/>
    <text x="522" y="279" fill="#7dd3fc" font-size="12.5" font-weight="700">暗礁 3：调出港股通流动性悬崖（只能卖不能买）</text>
    <text x="522" y="299" fill="#cbd5e1" font-size="11">每年 3/9 月检讨跌破恒生综指市值红线 → 被踢出港股通名单，</text>
    <text x="522" y="314" fill="#93c5fd" font-size="11">南向资金被锁死只卖不买，常引发无承接闪崩 −40%</text>

    <rect x="508" y="328" width="402" height="62" rx="8" fill="#111827" stroke="#475569"/>
    <text x="522" y="349" fill="#e2e8f0" font-size="12.5" font-weight="700">暗礁 4：无涨跌幅限制 + 离岸美元流动性冲击</text>
    <text x="522" y="369" fill="#94a3b8" font-size="11">黑天鹅单日可跌 50%–80%；且受美债利率/美元潮汐外资抽血</text>
    <text x="522" y="384" fill="#34d399" font-size="11">防御：只买高流动龙头 + 严控单票仓位 + 远离高杠杆</text>""",
    )

    # 19. 股票投资技术分析总论
    svgs["ta-four-step-filter.svg"] = svg_wrap(
        "技术分析实战四步过滤系统：先定趋势 → 再找时机 → 量能确认 → 止损风控",
        "单一指标永远存在震荡市/单边市失效边界；专业交易员用“多维度互补过滤”而非堆砌十个同质指标",
        """    <!-- 4 Step Horizontal Pipeline -->
    <rect x="32" y="84" width="204" height="214" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.6"/>
    <text x="134" y="112" text-anchor="middle" fill="#38bdf8" font-size="14" font-weight="700">Step 1 · 先定大趋势</text>
    <text x="134" y="132" text-anchor="middle" fill="#94a3b8" font-size="11">顺大势，逆小势</text>
    <line x1="48" y1="144" x2="220" y2="144" stroke="#334155"/>
    <text x="46" y="168" fill="#e2e8f0" font-size="12" font-weight="600">核心工具：</text>
    <text x="46" y="188" fill="#7dd3fc" font-size="11.5">• 200 日 / 60 日均线方向</text>
    <text x="46" y="208" fill="#7dd3fc" font-size="11.5">• MACD 零轴上/下体制</text>
    <text x="46" y="236" fill="#cbd5e1" font-size="11">过滤：均线空头排列时，</text>
    <text x="46" y="254" fill="#fca5a5" font-size="11">禁止盲目接飞刀抄底！</text>
    <text x="46" y="282" fill="#94a3b8" font-size="10.5">失效区：无方向窄幅横盘</text>

    <line x1="236" y1="190" x2="260" y2="190" stroke="#64748b" stroke-width="2" marker-end="url(#arrow)"/>

    <rect x="264" y="84" width="204" height="214" rx="12" fill="#0f172a" stroke="#a855f7" stroke-width="1.6"/>
    <text x="366" y="112" text-anchor="middle" fill="#c084fc" font-size="14" font-weight="700">Step 2 · 再找入场点</text>
    <text x="366" y="132" text-anchor="middle" fill="#94a3b8" font-size="11">找高赔率回踩/突破</text>
    <line x1="280" y1="144" x2="452" y2="144" stroke="#334155"/>
    <text x="278" y="168" fill="#e2e8f0" font-size="12" font-weight="600">核心工具：</text>
    <text x="278" y="188" fill="#d8b4fe" font-size="11.5">• RSI 牛熊漂移支撑位</text>
    <text x="278" y="208" fill="#d8b4fe" font-size="11.5">• 布林带 Squeeze 突破</text>
    <text x="278" y="236" fill="#cbd5e1" font-size="11">作用：避免在乖离率过大、</text>
    <text x="278" y="254" fill="#fcd34d" font-size="11">情绪最狂热时追高站岗</text>
    <text x="278" y="282" fill="#94a3b8" font-size="10.5">失效区：强单边指标钝化</text>

    <line x1="468" y1="190" x2="492" y2="190" stroke="#64748b" stroke-width="2" marker-end="url(#arrow)"/>

    <rect x="496" y="84" width="204" height="214" rx="12" fill="#0f172a" stroke="#fbbf24" stroke-width="1.6"/>
    <text x="598" y="112" text-anchor="middle" fill="#fbbf24" font-size="14" font-weight="700">Step 3 · 量能做验证</text>
    <text x="598" y="132" text-anchor="middle" fill="#94a3b8" font-size="11">真资金 vs 假突破</text>
    <line x1="512" y1="144" x2="684" y2="144" stroke="#334155"/>
    <text x="510" y="168" fill="#e2e8f0" font-size="12" font-weight="600">核心工具：</text>
    <text x="510" y="188" fill="#fde68a" font-size="11.5">• 突破放量 / 回踩缩量</text>
    <text x="510" y="208" fill="#fde68a" font-size="11.5">• 锚定 VWAP 机构成本线</text>
    <text x="510" y="236" fill="#cbd5e1" font-size="11">剔除：指数调样尾盘爆量、</text>
    <text x="510" y="254" fill="#cbd5e1" font-size="11">涨停板缩量与减持对倒失真</text>
    <text x="510" y="282" fill="#94a3b8" font-size="10.5">量在价先，拒绝无量诱多</text>

    <line x1="700" y1="190" x2="724" y2="190" stroke="#10b981" stroke-width="2" marker-end="url(#arrow-green)"/>

    <rect x="728" y="84" width="200" height="214" rx="12" fill="#0d221c" stroke="#10b981" stroke-width="1.8"/>
    <text x="828" y="112" text-anchor="middle" fill="#34d399" font-size="14" font-weight="700">Step 4 · 以损定仓</text>
    <text x="828" y="132" text-anchor="middle" fill="#a7f3d0" font-size="11">先算最坏亏多少</text>
    <line x1="744" y1="144" x2="912" y2="144" stroke="#10b981" stroke-opacity="0.4"/>
    <text x="742" y="168" fill="#e2e8f0" font-size="12" font-weight="600">铁律公式：</text>
    <text x="742" y="190" fill="#6ee7b7" font-size="11.5" font-weight="700">股数 = 最大允许亏损 ÷</text>
    <text x="742" y="208" fill="#6ee7b7" font-size="11.5" font-weight="700">       (买入价 − 止损价)</text>
    <text x="742" y="236" fill="#cbd5e1" font-size="11">单笔风险锁死在总资金</text>
    <text x="742" y="254" fill="#34d399" font-size="11.5" font-weight="700">1%–2% 以内，永不死扛</text>
    <text x="742" y="282" fill="#94a3b8" font-size="10.5">工具：计算器 Tab 4</text>

    <!-- Bottom Anti-Pattern Warning -->
    <rect x="32" y="318" width="896" height="90" rx="12" fill="#1e1b10" stroke="#f59e0b"/>
    <text x="52" y="344" fill="#fbbf24" font-size="13.5" font-weight="700">⚠️ 新手最常见误区：多重共线性（把 5 个同质指标叠在一起制造“虚假共振”）</text>
    <text x="52" y="368" fill="#e2e8f0" font-size="12">• MACD、均线金叉、TRIX 本质全是价格均线衍生物——同时看涨不代表 3 倍胜率，只代表同源信号重复念了 3 遍</text>
    <text x="52" y="390" fill="#cbd5e1" font-size="12">• 正确组合：1 个趋势指标（均线/MACD）+ 1 个震荡/波动指标（RSI/布林带）+ 1 个成交量结构（VWAP）+ 1 个仓位止损纪律</text>""",
    )

    # 20. 移动平均线技术分析详解: Mathematically computed Price + EMA + SMA + 200D curve
    n_pts = 80
    prices: list[float] = []
    for i in range(n_pts):
        if i < 28:
            p = 100 + i * 1.9 + 5.5 * math.sin(i * 0.55)
        elif i < 42:
            p = 153 - (i - 28) * 1.1 + 4.5 * math.sin(i * 0.6)
        elif i < 66:
            p = 138 - (i - 42) * 2.5 + 5.0 * math.sin(i * 0.65)
        else:
            p = 78 + (i - 66) * 2.1 + 3.5 * math.sin(i * 0.55)
        prices.append(p)

    def sma(arr: list[float], w: int) -> list[float]:
        out = []
        for i in range(len(arr)):
            s = max(0, i - w + 1)
            out.append(sum(arr[s : i + 1]) / (i - s + 1))
        return out

    def ema(arr: list[float], w: int) -> list[float]:
        k = 2.0 / (w + 1)
        out = [arr[0]]
        for v in arr[1:]:
            out.append(v * k + out[-1] * (1 - k))
        return out

    sma20 = sma(prices, 14)
    ema20 = ema(prices, 14)
    ma200 = sma(prices, 32)

    def map_xy(arr: list[float], x0: float, x1: float, y0: float, y1: float, lo: float, hi: float) -> str:
        xs_ = [x0 + (x1 - x0) * (i / (len(arr) - 1)) for i in range(len(arr))]
        ys_ = [y1 - (y1 - y0) * ((v - lo) / (hi - lo)) for v in arr]
        return polyline_pts(xs_, ys_)

    p_pts = map_xy(prices, 56, 566, 118, 338, 65, 165)
    ema_pts = map_xy(ema20, 56, 566, 118, 338, 65, 165)
    sma_pts = map_xy(sma20, 56, 566, 118, 338, 65, 165)
    m200_pts = map_xy(ma200, 56, 566, 118, 338, 65, 165)

    svgs["ma-comparison-200d.svg"] = svg_wrap(
        "移动平均线机制：EMA vs SMA 滞后性对比 × 200 日牛熊分界线防尾部大回撤",
        "EMA 赋予近期价格更高权重、拐点反应更快；200 日长期均线的核心价值不是赚最高点，而是帮你躲过深熊腰斩",
        f"""    <!-- Left Chart -->
    <rect x="32" y="76" width="556" height="332" rx="12" fill="#0f172a" stroke="#1e293b"/>
    <text x="50" y="102" fill="#f8fafc" font-size="13.5" font-weight="700">同一轮牛熊切换中的价格、EMA、SMA 与 200 日长均线轨迹</text>
    <line x1="56" y1="340" x2="568" y2="340" stroke="#334155" stroke-width="1.2"/>
    <line x1="56" y1="118" x2="56" y2="340" stroke="#334155" stroke-width="1.2"/>

    <!-- Shaded bear protection zone -->
    <rect x="348" y="118" width="166" height="222" fill="#ef4444" fill-opacity="0.09"/>
    <text x="431" y="136" text-anchor="middle" fill="#f87171" font-size="11" font-weight="700">跌破 200 日线防守区</text>
    <text x="431" y="152" text-anchor="middle" fill="#fca5a5" font-size="10.5">（规避主跌浪尾部暴跌）</text>

    <polyline fill="none" stroke="#94a3b8" stroke-width="1.8" points="{p_pts}"/>
    <polyline fill="none" stroke="#34d399" stroke-width="2.6" points="{ema_pts}"/>
    <polyline fill="none" stroke="#fbbf24" stroke-width="2.2" stroke-dasharray="5,3" points="{sma_pts}"/>
    <polyline fill="none" stroke="#38bdf8" stroke-width="2.8" points="{m200_pts}"/>

    <!-- Legend -->
    <line x1="56" y1="366" x2="78" y2="366" stroke="#94a3b8" stroke-width="2"/>
    <text x="84" y="370" fill="#cbd5e1" font-size="11">价格</text>
    <line x1="126" y1="366" x2="148" y2="366" stroke="#34d399" stroke-width="2.6"/>
    <text x="154" y="370" fill="#34d399" font-size="11" font-weight="600">EMA（反应更快）</text>
    <line x1="258" y1="366" x2="280" y2="366" stroke="#fbbf24" stroke-width="2.2" stroke-dasharray="5,3"/>
    <text x="286" y="370" fill="#fbbf24" font-size="11">SMA（平滑但更滞后）</text>
    <line x1="418" y1="366" x2="440" y2="366" stroke="#38bdf8" stroke-width="2.8"/>
    <text x="446" y="370" fill="#38bdf8" font-size="11" font-weight="600">200日牛熊分界线</text>
    <text x="56" y="394" fill="#94a3b8" font-size="11">拐点可见：见顶回落时 EMA 最先掉头，SMA 滞后；价格跌穿蓝线并反抽受阻确认空头体制</text>

    <!-- Right Takeaways -->
    <rect x="606" y="76" width="322" height="332" rx="12" fill="#0f172a" stroke="#1e293b"/>
    <text x="624" y="102" fill="#38bdf8" font-size="14" font-weight="700">四大均线实盘选型速查</text>

    <rect x="624" y="118" width="286" height="58" rx="8" fill="#111827" stroke="#334155"/>
    <text x="636" y="138" fill="#fbbf24" font-size="12" font-weight="700">SMA（简单算术均线）</text>
    <text x="636" y="158" fill="#cbd5e1" font-size="11">机构共识最强（50/200 日线），适合大周期支撑</text>

    <rect x="624" y="184" width="286" height="58" rx="8" fill="#0d221c" stroke="#10b981"/>
    <text x="636" y="204" fill="#34d399" font-size="12" font-weight="700">EMA（指数加权均线）</text>
    <text x="636" y="224" fill="#cbd5e1" font-size="11">近期权重高、消除旧数据“掉崖效应”，波段首选</text>

    <rect x="624" y="250" width="286" height="58" rx="8" fill="#111827" stroke="#334155"/>
    <text x="636" y="270" fill="#c084fc" font-size="12" font-weight="700">VWMA（成交量加权均线）</text>
    <text x="636" y="290" fill="#cbd5e1" font-size="11">放量日权重更高，贴近真实资金平均持仓成本</text>

    <rect x="624" y="318" width="286" height="74" rx="8" fill="#2b1215" stroke="#ef4444"/>
    <text x="636" y="339" fill="#f87171" font-size="12" font-weight="700">⚠️ 均线致命天敌：震荡市反复打脸</text>
    <text x="636" y="359" fill="#e2e8f0" font-size="11">横盘期均线粘合纠缠，金叉买死叉卖会连续磨损；</text>
    <text x="636" y="377" fill="#fca5a5" font-size="11">对策：引入 2%–3% 缓冲区或月度收盘确认滤波</text>""",
    )

    # 21. MACD技术分析详解: Exact mathematical MACD (DIF, DEA, Histogram + Divergence)
    m_prices = [
        100 + 22 * math.sin(i * 0.14) + 0.55 * i - (18 if i > 52 else 0) * ((i - 52) / 28.0)
        for i in range(80)
    ]
    # Add second higher price peak with lower momentum (bearish divergence) around i=48
    for i in range(36, 56):
        m_prices[i] += 9 * math.sin((i - 36) / 20.0 * math.pi)
    e12 = ema(m_prices, 10)
    e26 = ema(m_prices, 22)
    dif = [a - b for a, b in zip(e12, e26)]
    dea = ema(dif, 8)
    hist = [(a - b) * 2 for a, b in zip(dif, dea)]

    p_top = map_xy(m_prices, 56, 610, 126, 192, min(m_prices) - 4, max(m_prices) + 4)
    m_lo, m_hi = min(min(dif), min(hist)) - 1.5, max(max(dif), max(hist)) + 1.5
    zero_y = 356 - (356 - 224) * ((0 - m_lo) / (m_hi - m_lo))
    dif_pts = map_xy(dif, 56, 610, 224, 356, m_lo, m_hi)
    dea_pts = map_xy(dea, 56, 610, 224, 356, m_lo, m_hi)

    bars_svg = []
    for i, h in enumerate(hist):
        x = 56 + (610 - 56) * (i / (len(hist) - 1))
        y = 356 - (356 - 224) * ((h - m_lo) / (m_hi - m_lo))
        top = min(y, zero_y)
        bh = max(1.0, abs(y - zero_y))
        col = "#ef4444" if h >= 0 else "#10b981"  # A-share red=up, green=down
        bars_svg.append(f'<rect x="{x - 2.2:.1f}" y="{top:.1f}" width="4.4" height="{bh:.1f}" fill="{col}" fill-opacity="0.72"/>')

    svgs["macd-anatomy.svg"] = svg_wrap(
        "MACD 物理结构拆解：DIF（速度）· DEA（均速）· 红绿柱（加速度）与顶背离",
        "MACD 本质是两条指数均线之差（EMA12 − EMA26）：红柱缩短代表上涨加速度衰减，零轴是区分多空体制的分水岭",
        f"""    <!-- Left Dual Pane Chart -->
    <rect x="32" y="76" width="602" height="332" rx="12" fill="#0f172a" stroke="#1e293b"/>
    <text x="50" y="98" fill="#94a3b8" font-size="11.5" font-weight="600">上窗：股价走势（价格创出新高 P2 &gt; P1）</text>
    <polyline fill="none" stroke="#f8fafc" stroke-width="2.4" points="{p_top}"/>
    <line x1="176" y1="138" x2="396" y2="128" stroke="#f59e0b" stroke-width="1.6" stroke-dasharray="4,3"/>
    <text x="410" y="128" fill="#fbbf24" font-size="11" font-weight="700">价格新高 ↑（P2 &gt; P1）</text>

    <!-- Divider -->
    <line x1="48" y1="202" x2="616" y2="202" stroke="#334155" stroke-width="1"/>
    <text x="50" y="218" fill="#94a3b8" font-size="11.5" font-weight="600">下窗：MACD 指标（DIF 白线 · DEA 黄线 · 零轴与红绿动能柱）</text>
    <line x1="56" y1="{zero_y:.1f}" x2="610" y2="{zero_y:.1f}" stroke="#64748b" stroke-width="1.2" stroke-dasharray="5,3"/>
    <text x="614" y="{zero_y + 4:.1f}" fill="#94a3b8" font-size="10">0轴</text>
    {''.join(bars_svg)}
    <polyline fill="none" stroke="#38bdf8" stroke-width="2.4" points="{dif_pts}"/>
    <polyline fill="none" stroke="#fbbf24" stroke-width="2" points="{dea_pts}"/>
    <line x1="162" y1="226" x2="390" y2="250" stroke="#ef4444" stroke-width="1.8" stroke-dasharray="4,3"/>
    <text x="285" y="230" text-anchor="middle" fill="#f87171" font-size="11" font-weight="700">DIF 高点降低 ↓（顶背离！）</text>

    <text x="56" y="388" fill="#cbd5e1" font-size="11">A 股配色习惯：红柱 = 多头动能放大 · 绿柱 = 空头动能放大；零轴上方金叉胜率远高于零轴下方</text>

    <!-- Right Cheat Sheet -->
    <rect x="652" y="76" width="276" height="332" rx="12" fill="#0f172a" stroke="#1e293b"/>
    <text x="670" y="102" fill="#38bdf8" font-size="14" font-weight="700">MACD 四大实战铁律</text>

    <rect x="668" y="118" width="244" height="62" rx="8" fill="#111827" stroke="#334155"/>
    <text x="680" y="138" fill="#38bdf8" font-size="12" font-weight="700">1. 先看零轴，再看金叉</text>
    <text x="680" y="158" fill="#cbd5e1" font-size="11">零轴上金叉 = 顺势回调再启动；</text>
    <text x="680" y="172" fill="#94a3b8" font-size="11">零轴下金叉多为下跌中继反抽</text>

    <rect x="668" y="188" width="244" height="62" rx="8" fill="#0d221c" stroke="#10b981"/>
    <text x="680" y="208" fill="#34d399" font-size="12" font-weight="700">2. 红绿柱领先金死叉</text>
    <text x="680" y="228" fill="#cbd5e1" font-size="11">柱体「由长变短」代表加速度衰减，</text>
    <text x="680" y="242" fill="#cbd5e1" font-size="11">比真正死叉早 3–5 根 K 线预警</text>

    <rect x="668" y="258" width="244" height="62" rx="8" fill="#2b1215" stroke="#ef4444"/>
    <text x="680" y="278" fill="#f87171" font-size="12" font-weight="700">3. 严防强趋势“连续背离钝化”</text>
    <text x="680" y="298" fill="#cbd5e1" font-size="11">主升浪可连续 3 次顶背离仍暴涨，</text>
    <text x="680" y="312" fill="#fca5a5" font-size="11">必须等「跌破趋势线/死叉」才确认</text>

    <rect x="668" y="328" width="244" height="62" rx="8" fill="#1e1b10" stroke="#f59e0b"/>
    <text x="680" y="348" fill="#fbbf24" font-size="12" font-weight="700">4. 长周期改用 PPO 百分比版</text>
    <text x="680" y="368" fill="#cbd5e1" font-size="11">股价从 10 元涨到 100 元后绝对差值</text>
    <text x="680" y="382" fill="#cbd5e1" font-size="11">失真，跨十年复盘需用 (E12−E26)/E26</text>""",
    )

    # 22. RSI技术分析详解: Bull regime (40-80) vs Bear regime (20-60)
    bull_rsi = [52, 65, 76, 61, 44, 58, 72, 81, 66, 46, 60, 78, 70, 48, 64, 79]
    bear_rsi = [48, 34, 21, 38, 56, 41, 24, 18, 36, 54, 40, 22, 31, 52, 35, 20]
    bull_pts = map_xy(bull_rsi, 60, 456, 124, 326, 0, 100)
    bear_pts = map_xy(bear_rsi, 516, 912, 124, 326, 0, 100)

    def y_rsi(v: float) -> float:
        return 326 - (326 - 124) * (v / 100.0)

    svgs["rsi-regime-shift.svg"] = svg_wrap(
        "RSI 强弱指标核心真相：牛熊动态漂移区间（40–80 vs 20–60）",
        "死背教科书“超 70 就卖、跌破 30 就抄底”在趋势市会被反复血洗——RSI 的有效阈值会随牛熊体制上下漂移",
        f"""    <!-- Left: Bull Regime -->
    <rect x="32" y="76" width="440" height="332" rx="12" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <text x="50" y="102" fill="#34d399" font-size="14" font-weight="700">体制 A：牛市上升趋势（RSI 漂移至 40–80 区间）</text>

    <!-- Band 40-80 -->
    <rect x="60" y="{y_rsi(80):.1f}" width="396" height="{y_rsi(40) - y_rsi(80):.1f}" fill="#10b981" fill-opacity="0.11"/>
    <line x1="60" y1="{y_rsi(80):.1f}" x2="456" y2="{y_rsi(80):.1f}" stroke="#ef4444" stroke-dasharray="4,3"/>
    <line x1="60" y1="{y_rsi(70):.1f}" x2="456" y2="{y_rsi(70):.1f}" stroke="#475569" stroke-dasharray="2,3"/>
    <line x1="60" y1="{y_rsi(40):.1f}" x2="456" y2="{y_rsi(40):.1f}" stroke="#10b981" stroke-width="1.6" stroke-dasharray="5,3"/>
    <text x="54" y="{y_rsi(80) + 4:.1f}" text-anchor="end" fill="#f87171" font-size="10.5">80</text>
    <text x="54" y="{y_rsi(70) + 4:.1f}" text-anchor="end" fill="#64748b" font-size="10">70</text>
    <text x="54" y="{y_rsi(40) + 4:.1f}" text-anchor="end" fill="#34d399" font-size="10.5" font-weight="700">40</text>

    <polyline fill="none" stroke="#34d399" stroke-width="3" points="{bull_pts}"/>
    <text x="258" y="{y_rsi(40) + 18:.1f}" text-anchor="middle" fill="#6ee7b7" font-size="11.5" font-weight="700">牛市回踩 40–45 即企稳（根本等不到 30！）</text>

    <rect x="50" y="338" width="406" height="56" rx="8" fill="#0d221c" stroke="#10b981" stroke-opacity="0.5"/>
    <text x="64" y="360" fill="#e2e8f0" font-size="11.5">• 教训：牛市里 RSI 冲上 70 代表强势加速，盲目卖出极易踏空主升浪</text>
    <text x="64" y="380" fill="#34d399" font-size="11.5" font-weight="600">• 正确用法：以 40–45 作为趋势回调买点，80+ 才考虑分批减仓</text>

    <!-- Right: Bear Regime -->
    <rect x="488" y="76" width="440" height="332" rx="12" fill="#0f172a" stroke="#ef4444" stroke-width="1.5"/>
    <text x="506" y="102" fill="#f87171" font-size="14" font-weight="700">体制 B：熊市下跌趋势（RSI 漂移至 20–60 区间）</text>

    <!-- Band 20-60 -->
    <rect x="516" y="{y_rsi(60):.1f}" width="396" height="{y_rsi(20) - y_rsi(60):.1f}" fill="#ef4444" fill-opacity="0.11"/>
    <line x1="516" y1="{y_rsi(60):.1f}" x2="912" y2="{y_rsi(60):.1f}" stroke="#ef4444" stroke-width="1.6" stroke-dasharray="5,3"/>
    <line x1="516" y1="{y_rsi(30):.1f}" x2="912" y2="{y_rsi(30):.1f}" stroke="#475569" stroke-dasharray="2,3"/>
    <line x1="516" y1="{y_rsi(20):.1f}" x2="912" y2="{y_rsi(20):.1f}" stroke="#38bdf8" stroke-dasharray="4,3"/>
    <text x="510" y="{y_rsi(60) + 4:.1f}" text-anchor="end" fill="#f87171" font-size="10.5" font-weight="700">60</text>
    <text x="510" y="{y_rsi(30) + 4:.1f}" text-anchor="end" fill="#64748b" font-size="10">30</text>
    <text x="510" y="{y_rsi(20) + 4:.1f}" text-anchor="end" fill="#38bdf8" font-size="10.5">20</text>

    <polyline fill="none" stroke="#f87171" stroke-width="3" points="{bear_pts}"/>
    <text x="714" y="{y_rsi(60) - 8:.1f}" text-anchor="middle" fill="#fca5a5" font-size="11.5" font-weight="700">熊市反弹至 55–60 即遇阻回落（逃命区）</text>

    <rect x="506" y="338" width="406" height="56" rx="8" fill="#2b1215" stroke="#ef4444" stroke-opacity="0.5"/>
    <text x="520" y="360" fill="#e2e8f0" font-size="11.5">• 教训：跌破 30 可以再跌到 15，引发“假底背离”连续套牢抄底盘</text>
    <text x="520" y="380" fill="#fca5a5" font-size="11.5" font-weight="600">• 正确用法：必须等 RSI 重新站上 50 中轴 + 价格突破趋势线才确认反转</text>""",
    )

    # 23. 布林带技术分析详解: Squeeze -> Headfake -> Walking the Bands
    b_xs = [60 + i * 7.8 for i in range(72)]
    mid = []
    upper = []
    lower = []
    b_price = []
    for i in range(72):
        if i < 24:
            m = 100 + 1.5 * math.sin(i * 0.35)
            sd = 14 - i * 0.44
            p = m + sd * 0.65 * math.sin(i * 0.7)
        elif i < 34:
            m = 100
            sd = 3.5
            # Slight downward headfake at i=30-32
            p = 100 - (5.2 if 29 <= i <= 32 else 0.8 * math.sin(i))
        else:
            t = i - 34
            m = 100 + t * 1.45
            sd = 3.8 + min(15.0, t * 0.52)
            p = m + sd * (0.86 if t > 3 else 0.5) + 1.4 * math.sin(t * 0.8)
        mid.append(m)
        upper.append(m + 2 * sd)
        lower.append(m - 2 * sd)
        b_price.append(p)

    lo_b, hi_b = 65.0, 195.0
    def m_b(arr: list[float]) -> str:
        ys_ = [342 - (342 - 108) * ((v - lo_b) / (hi_b - lo_b)) for v in arr]
        return polyline_pts(b_xs, ys_)

    up_pts = m_b(upper)
    mid_pts = m_b(mid)
    lo_pts = m_b(lower)
    bp_pts = m_b(b_price)

    svgs["bollinger-squeeze-walk.svg"] = svg_wrap(
        "布林带（Bollinger Bands）三阶段实战：极度收口 → 假动作甩尾 → 沿轨单边漫步",
        "触碰上轨绝不是“超买必跌”！真正的高赔率形态是：Bandwidth 降至历史低位收口（Squeeze）后的放量单边开口",
        f"""    <!-- Main Chart -->
    <rect x="32" y="76" width="606" height="332" rx="12" fill="#0f172a" stroke="#1e293b"/>
    <rect x="242" y="102" width="90" height="248" fill="#fbbf24" fill-opacity="0.10" stroke="#f59e0b" stroke-dasharray="4,3"/>
    <text x="287" y="120" text-anchor="middle" fill="#fbbf24" font-size="11.5" font-weight="700">① Squeeze 收口</text>
    <text x="287" y="136" text-anchor="middle" fill="#fde68a" font-size="10">波动率降至冰点</text>

    <polyline fill="none" stroke="#38bdf8" stroke-width="2" stroke-dasharray="5,3" points="{up_pts}"/>
    <polyline fill="none" stroke="#64748b" stroke-width="1.5" points="{mid_pts}"/>
    <polyline fill="none" stroke="#38bdf8" stroke-width="2" stroke-dasharray="5,3" points="{lo_pts}"/>
    <polyline fill="none" stroke="#34d399" stroke-width="2.8" points="{bp_pts}"/>

    <!-- Callouts -->
    <circle cx="{b_xs[31]:.1f}" cy="{342 - (342 - 108) * ((b_price[31] - lo_b) / (hi_b - lo_b)):.1f}" r="5" fill="#ef4444"/>
    <text x="292" y="330" text-anchor="middle" fill="#fca5a5" font-size="11" font-weight="700">② 向下假动作洗盘（Headfake）</text>

    <text x="488" y="126" text-anchor="middle" fill="#34d399" font-size="12" font-weight="700">③ 沿上轨漫步（Walking the Bands）</text>
    <text x="488" y="144" text-anchor="middle" fill="#a7f3d0" font-size="10.5">强趋势期连续贴上轨运行，切忌逆势摸顶做空！</text>

    <text x="56" y="388" fill="#94a3b8" font-size="11">虚线 = 上下轨（20 日均线 ± 2 倍标准差）· 灰线 = 中轨（20 日均线）· 绿线 = 价格轨迹</text>

    <!-- Right Strategy Cards -->
    <rect x="656" y="76" width="272" height="332" rx="12" fill="#0f172a" stroke="#1e293b"/>
    <text x="674" y="102" fill="#38bdf8" font-size="14" font-weight="700">布林带实战三大纪律</text>

    <rect x="672" y="118" width="240" height="82" rx="8" fill="#1e1b10" stroke="#f59e0b"/>
    <text x="684" y="138" fill="#fbbf24" font-size="12" font-weight="700">1. 看 Bandwidth 历史分位</text>
    <text x="684" y="158" fill="#e2e8f0" font-size="11">带宽 (上轨−下轨)/中轨 压缩至近</text>
    <text x="684" y="174" fill="#e2e8f0" font-size="11">1 年最低 10% 分位 → 大变盘前夜，</text>
    <text x="684" y="190" fill="#fde68a" font-size="11">但收口本身不指明向上还是向下</text>

    <rect x="672" y="210" width="240" height="82" rx="8" fill="#0d221c" stroke="#10b981"/>
    <text x="684" y="230" fill="#34d399" font-size="12" font-weight="700">2. 用 W 底 / M 顶捕捉反转</text>
    <text x="684" y="250" fill="#e2e8f0" font-size="11">真底部 W 底特征：第一低点砸穿下轨，</text>
    <text x="684" y="266" fill="#e2e8f0" font-size="11">第二低点哪怕价格更低却“收在下轨内”</text>
    <text x="684" y="282" fill="#6ee7b7" font-size="11">代表空头抛压彻底衰竭</text>

    <rect x="672" y="302" width="240" height="88" rx="8" fill="#2b1215" stroke="#ef4444"/>
    <text x="684" y="322" fill="#f87171" font-size="12" font-weight="700">3. 破除“碰上轨就卖”毒鸡汤</text>
    <text x="684" y="342" fill="#e2e8f0" font-size="11">震荡箱体里“碰上轨卖、碰下轨买”有效；</text>
    <text x="684" y="358" fill="#e2e8f0" font-size="11">一旦开口启动主升浪，中轨（20日线）</text>
    <text x="684" y="374" fill="#fca5a5" font-size="11">才是真正的趋势防守止盈线</text>""",
    )

    # 24. 成交量技术分析详解
    svgs["volume-vwap-distortions.svg"] = svg_wrap(
        "成交量实战去噪：破除「主力净流入」幻觉 × 锚定 VWAP × 五大微观失真",
        "买一笔必有一笔卖出，全市场“资金净流入”在会计上恒等于零；看懂真实量价关系必须过滤本土微观失真",
        """    <!-- Top Left: Myth Busting -->
    <rect x="32" y="76" width="440" height="156" rx="12" fill="#2b1215" stroke="#ef4444" stroke-width="1.5"/>
    <text x="50" y="102" fill="#f87171" font-size="14" font-weight="700">❌ 破除行情软件第一伪概念：「主力资金净流入」</text>
    <text x="50" y="126" fill="#e2e8f0" font-size="12">• 软件算法本质：仅仅是「主动吃卖盘的大单成交额 − 主动砸买盘大单」</text>
    <text x="50" y="148" fill="#cbd5e1" font-size="11.5">• 致命漏洞 1：机构算法拆单（TWAP/VWAP）把大买单拆成几千笔小单，</text>
    <text x="50" y="166" fill="#fca5a5" font-size="11.5">  软件反而显示“主力净流出、散户净流入”，实为机构悄悄吸筹！</text>
    <text x="50" y="190" fill="#cbd5e1" font-size="11.5">• 致命漏洞 2：游资对倒大单扫货制造“天量主力净流入”引诱散户接盘</text>
    <text x="50" y="214" fill="#94a3b8" font-size="11">结论：看换手率、量价配合与季报机构持仓，别迷信软件红绿净流入柱</text>

    <!-- Top Right: Anchored VWAP -->
    <rect x="488" y="76" width="440" height="156" rx="12" fill="#0d221c" stroke="#10b981" stroke-width="1.5"/>
    <text x="506" y="102" fill="#34d399" font-size="14" font-weight="700">✅ 机构级量价工具：锚定成交量加权均价（Anchored VWAP）</text>
    <text x="506" y="128" fill="#f8fafc" font-size="12.5" font-weight="700">VWAP = Σ(成交价 × 成交量) ÷ Σ(成交量)</text>
    <text x="506" y="154" fill="#e2e8f0" font-size="12">• 起点锚定在：重大财报缺口日 / 阶段大底 / 历史大顶 / 政策反转日</text>
    <text x="506" y="176" fill="#cbd5e1" font-size="11.5">• 物理含义：自关键事件以来，所有入场参与者的真实平均持仓成本线</text>
    <text x="506" y="198" fill="#6ee7b7" font-size="11.5" font-weight="600">• 实盘威力：价格回踩锚定 VWAP 不破 = 资金共识强支撑；</text>
    <text x="506" y="216" fill="#6ee7b7" font-size="11.5">  反弹至大顶锚定 VWAP 受阻 = 巨量套牢盘解套抛压区</text>

    <!-- Bottom: 5 A-Share Microstructure Distortions -->
    <rect x="32" y="250" width="896" height="158" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.4"/>
    <text x="52" y="276" fill="#38bdf8" font-size="14" font-weight="700">A 股成交量分析必须剔除的五大微观失真（防止把假量当真信号）</text>

    <rect x="50" y="292" width="164" height="100" rx="8" fill="#111827" stroke="#334155"/>
    <text x="132" y="314" text-anchor="middle" fill="#fbbf24" font-size="12" font-weight="700">1. 一字涨跌停缩量</text>
    <text x="60" y="336" fill="#cbd5e1" font-size="10.5">封死涨停无卖盘导致极度</text>
    <text x="60" y="352" fill="#cbd5e1" font-size="10.5">缩量，这是极端强势而非</text>
    <text x="60" y="368" fill="#cbd5e1" font-size="10.5">“量价背离”，勿机械套公式</text>

    <rect x="224" y="292" width="164" height="100" rx="8" fill="#111827" stroke="#334155"/>
    <text x="306" y="314" text-anchor="middle" fill="#fbbf24" font-size="12" font-weight="700">2. 指数调样尾盘爆量</text>
    <text x="234" y="336" fill="#cbd5e1" font-size="10.5">MSCI/沪深300 调样日最后</text>
    <text x="234" y="352" fill="#cbd5e1" font-size="10.5">3 分钟被动基金机械成交，</text>
    <text x="234" y="368" fill="#cbd5e1" font-size="10.5">不代表主动资金看多或看空</text>

    <rect x="398" y="292" width="164" height="100" rx="8" fill="#111827" stroke="#334155"/>
    <text x="480" y="314" text-anchor="middle" fill="#fbbf24" font-size="12" font-weight="700">3. 高频量化刷量</text>
    <text x="408" y="336" fill="#cbd5e1" font-size="10.5">小微盘量化 T0 换手拉高</text>
    <text x="408" y="352" fill="#cbd5e1" font-size="10.5">名义成交额，需结合流通</text>
    <text x="408" y="368" fill="#cbd5e1" font-size="10.5">市值换手率做跨年归一化</text>

    <rect x="572" y="292" width="164" height="100" rx="8" fill="#111827" stroke="#334155"/>
    <text x="654" y="314" text-anchor="middle" fill="#fbbf24" font-size="12" font-weight="700">4. 限售股解禁换手</text>
    <text x="582" y="336" fill="#cbd5e1" font-size="10.5">定增/原始股解禁期放巨量</text>
    <text x="582" y="352" fill="#cbd5e1" font-size="10.5">往往是减持派发筹码，</text>
    <text x="582" y="368" fill="#cbd5e1" font-size="10.5">必须优先查解禁日历</text>

    <rect x="746" y="292" width="164" height="100" rx="8" fill="#111827" stroke="#334155"/>
    <text x="828" y="314" text-anchor="middle" fill="#fbbf24" font-size="12" font-weight="700">5. 自由流通盘口径</text>
    <text x="756" y="336" fill="#cbd5e1" font-size="10.5">大股东持股 70% 的公司</text>
    <text x="756" y="352" fill="#cbd5e1" font-size="10.5">表面换手 3% = 真实自由</text>
    <text x="756" y="368" fill="#cbd5e1" font-size="10.5">流通盘换手高达 10%！</text>""",
    )

    # 25. 投资研究工作流、去噪信息源与收益归因指南
    svgs["research-workflow-attribution.svg"] = svg_wrap(
        "低噪音个人投研操作系统：信息金字塔 → 30–50 股票池 → Beta/Alpha 归因闭环",
        "90% 的日常盘中资讯是情绪噪音；用工程化工作流把精力集中在财报原文、核心池跟踪与年度收益拆解上",
        """    <!-- Left: Information Pyramid -->
    <rect x="32" y="76" width="286" height="332" rx="12" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <text x="175" y="102" text-anchor="middle" fill="#34d399" font-size="14" font-weight="700">① 去噪信息金字塔</text>

    <polygon points="175,118 245,190 105,190" fill="#10b981" fill-opacity="0.32" stroke="#10b981" stroke-width="1.6"/>
    <text x="175" y="164" text-anchor="middle" fill="#ecfdf5" font-size="12" font-weight="700">一级信源 (70%精力)</text>
    <text x="175" y="181" text-anchor="middle" fill="#a7f3d0" font-size="10">年报 · 公告 · 纪要 · 官数</text>

    <polygon points="105,196 245,196 278,266 72,266" fill="#38bdf8" fill-opacity="0.22" stroke="#38bdf8" stroke-width="1.4"/>
    <text x="175" y="226" text-anchor="middle" fill="#e0f2fe" font-size="12" font-weight="700">二级加工 (25%精力)</text>
    <text x="175" y="246" text-anchor="middle" fill="#93c5fd" font-size="10.5">行业深度研报 · 产业链数据</text>

    <polygon points="72,272 278,272 302,340 48,340" fill="#ef4444" fill-opacity="0.20" stroke="#ef4444" stroke-width="1.4"/>
    <text x="175" y="302" text-anchor="middle" fill="#fecaca" font-size="12" font-weight="700">三级噪音 (≤5% · 主动屏蔽)</text>
    <text x="175" y="322" text-anchor="middle" fill="#fca5a5" font-size="10.5">盘中弹窗 · 股吧情绪 · 标题党小作文</text>

    <text x="175" y="372" text-anchor="middle" fill="#cbd5e1" font-size="11">四类藏宝公告：股权激励底牌 · 注销回购</text>
    <text x="175" y="390" text-anchor="middle" fill="#cbd5e1" font-size="11">定增募投产能 · 大股东增减持承诺</text>

    <!-- Middle: Layered Pool -->
    <rect x="337" y="76" width="286" height="332" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="480" y="102" text-anchor="middle" fill="#38bdf8" font-size="14" font-weight="700">② 分层股票池与卡片管理</text>

    <rect x="355" y="122" width="250" height="72" rx="10" fill="#0d221c" stroke="#10b981"/>
    <text x="480" y="146" text-anchor="middle" fill="#34d399" font-size="13" font-weight="700">持仓层（5 – 12 只核心标的）</text>
    <text x="480" y="168" text-anchor="middle" fill="#e2e8f0" font-size="11.5">每只必配 1 页《核心假设监控卡片》</text>
    <text x="480" y="185" text-anchor="middle" fill="#94a3b8" font-size="10.5">财报季逐项核对假设兑现 vs 证伪红线</text>

    <rect x="355" y="206" width="250" height="72" rx="10" fill="#172033" stroke="#38bdf8"/>
    <text x="480" y="230" text-anchor="middle" fill="#38bdf8" font-size="13" font-weight="700">备选击球池（15 – 25 只）</text>
    <text x="480" y="252" text-anchor="middle" fill="#e2e8f0" font-size="11.5">质地已过关，唯独嫌贵 → 挂理想买价</text>
    <text x="480" y="269" text-anchor="middle" fill="#94a3b8" font-size="10.5">大盘暴跌错杀时从容拔枪，绝不临时选股</text>

    <rect x="355" y="290" width="250" height="72" rx="10" fill="#1e1b10" stroke="#f59e0b"/>
    <text x="480" y="314" text-anchor="middle" fill="#fbbf24" font-size="13" font-weight="700">行业观察与反例池（10 – 15 只）</text>
    <text x="480" y="336" text-anchor="middle" fill="#e2e8f0" font-size="11.5">盯龙头竞品、上游原材料与周期拐点</text>
    <text x="480" y="353" text-anchor="middle" fill="#94a3b8" font-size="10.5">交叉验证持仓护城河是否遭侵蚀</text>

    <text x="480" y="388" text-anchor="middle" fill="#6ee7b7" font-size="11">模板见：docs/templates/股票核心假设监控卡片.md</text>

    <!-- Right: Attribution & Error Log -->
    <rect x="642" y="76" width="286" height="332" rx="12" fill="#0f172a" stroke="#a855f7" stroke-width="1.5"/>
    <text x="785" y="102" text-anchor="middle" fill="#c084fc" font-size="14" font-weight="700">③ 年度收益归因与错题进化</text>

    <rect x="660" y="122" width="250" height="106" rx="10" fill="#1a1326" stroke="#a855f7"/>
    <text x="785" y="146" text-anchor="middle" fill="#e9d5ff" font-size="12.5" font-weight="700">总收益 = 大盘 Beta + 风格 + 真 Alpha</text>
    <text x="674" y="170" fill="#cbd5e1" font-size="11.5">• 别把牛市大盘普涨 30% 当成自己股神</text>
    <text x="674" y="190" fill="#cbd5e1" font-size="11.5">• 连续 3 年跑输沪深300/标普500 →</text>
    <text x="674" y="208" fill="#fbbf24" font-size="11.5" font-weight="600">  诚实将 70%+ 仓位切回低费宽基 ETF！</text>

    <rect x="660" y="242" width="250" height="122" rx="10" fill="#111827" stroke="#334155"/>
    <text x="785" y="264" text-anchor="middle" fill="#34d399" font-size="12.5" font-weight="700">决策质量 × 盈亏结果 四象限</text>
    <text x="674" y="288" fill="#34d399" font-size="11.5">• 逻辑对 + 赚钱：复制并写进 SOP</text>
    <text x="674" y="308" fill="#38bdf8" font-size="11.5">• 逻辑对 + 亏钱：正常概率，坚持纪律</text>
    <text x="674" y="328" fill="#fbbf24" font-size="11.5">• 逻辑错 + 赚钱：最危险！靠运气迟早还</text>
    <text x="674" y="348" fill="#f87171" font-size="11.5">• 逻辑错 + 亏钱：写进《交易日志》红线</text>

    <text x="785" y="388" text-anchor="middle" fill="#c084fc" font-size="11">表格见：交易日志与年度收益归因表.csv</text>""",
    )

    # 26. 宏观事件下的交易纪律与资产配置
    svgs["macro-event-playbook.svg"] = svg_wrap(
        "重大宏观事件（CPI / 非农 / FOMC）三阶段执行清单与相关性风控",
        "普通投资者在数据公布秒级冲进场，本质是和华尔街毫秒级量化算法裸奔对赌——事前压力测试远胜事中情绪操作",
        """    <!-- Timeline Bar -->
    <line x1="90" y1="108" x2="870" y2="108" stroke="#334155" stroke-width="3"/>
    <circle cx="175" cy="108" r="10" fill="#38bdf8"/>
    <circle cx="480" cy="108" r="10" fill="#ef4444"/>
    <circle cx="785" cy="108" r="10" fill="#10b981"/>

    <!-- Stage 1 -->
    <rect x="32" y="132" width="286" height="176" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="175" y="158" text-anchor="middle" fill="#38bdf8" font-size="14" font-weight="700">阶段 1：发布前 24 小时（事前备战）</text>
    <text x="48" y="186" fill="#e2e8f0" font-size="12">① 明确市场一致预期（Consensus）</text>
    <text x="48" y="206" fill="#94a3b8" font-size="11">例：预期 CPI 2.8%，资产已提前定价</text>
    <text x="48" y="232" fill="#e2e8f0" font-size="12">② 做「±3% 跳空压力测试」</text>
    <text x="48" y="252" fill="#94a3b8" font-size="11">杠杆/期权卖方仓位提前降到睡得着觉</text>
    <text x="48" y="278" fill="#6ee7b7" font-size="12" font-weight="600">③ 写下条件单：若超预期跌至 X 则分批买</text>

    <!-- Stage 2 -->
    <rect x="337" y="132" width="286" height="176" rx="12" fill="#2b1215" stroke="#ef4444" stroke-width="1.6"/>
    <text x="480" y="158" text-anchor="middle" fill="#f87171" font-size="14" font-weight="700">阶段 2：公布后 0–30 分钟（管住手！）</text>
    <text x="353" y="186" fill="#fca5a5" font-size="12" font-weight="700">🚫 严禁市价单追涨杀跌！</text>
    <text x="353" y="210" fill="#e2e8f0" font-size="11.5">• 前 5 分钟点差极宽、多空双杀“画门”</text>
    <text x="353" y="232" fill="#e2e8f0" font-size="11.5">• FOMC 决议声明 vs 30 分钟后鲍威尔</text>
    <text x="353" y="250" fill="#e2e8f0" font-size="11.5">  发布会经常出现 180° 方向大反转</text>
    <text x="353" y="278" fill="#fbbf24" font-size="12" font-weight="600">只看不动：重点盯 2Y 美债与美元真实方向</text>

    <!-- Stage 3 -->
    <rect x="642" y="132" width="286" height="176" rx="12" fill="#0d221c" stroke="#10b981" stroke-width="1.5"/>
    <text x="785" y="158" text-anchor="middle" fill="#34d399" font-size="14" font-weight="700">阶段 3：次日收盘后（体制确认）</text>
    <text x="658" y="186" fill="#e2e8f0" font-size="12">① 看“利空不跌 / 利好不涨”的定价信号</text>
    <text x="658" y="206" fill="#94a3b8" font-size="11">往往比数据本身更诚实反映仓位拥挤度</text>
    <text x="658" y="232" fill="#e2e8f0" font-size="12">② 核查是否改变中长期宏观体制</text>
    <text x="658" y="252" fill="#94a3b8" font-size="11">单月噪音不改仓位；连续 3 月趋势才调仓</text>
    <text x="658" y="278" fill="#6ee7b7" font-size="12" font-weight="600">③ 按既定再平衡计划冷静执行，拒绝复仇交易</text>

    <!-- Bottom Correlation Warning -->
    <rect x="32" y="326" width="896" height="82" rx="12" fill="#1e1b10" stroke="#f59e0b"/>
    <text x="52" y="352" fill="#fbbf24" font-size="13.5" font-weight="700">⚠️ 宏观事件下的隐藏地雷：伪分散（同向相关性风险）</text>
    <text x="52" y="376" fill="#e2e8f0" font-size="12">• 同时持有「纳指科技 + 恒生科技 + 30Y 超长美债 + 比特币」，看似分散 4 类资产，实则全是同一个赌注——“赌美债实际利率下行”！</text>
    <text x="52" y="396" fill="#cbd5e1" font-size="11.5">• 真正分散：控制暴露于同一宏观因子（利率 / 通胀 / 美元）的合计仓位上限，搭配低相关现金、短债、红利与黄金</text>""",
    )

    # 27. 案例解剖 4：银行股 PB-ROE 深度解剖与不良率排雷
    svgs["bank-pb-roe-matrix.svg"] = svg_wrap(
        "银行股 PB-ROE 估值坐标 × 五道不良资产排雷安检门",
        "银行是高杠杆经营风险的特殊物种：表面 0.4x PB 可能是藏着巨额隐性坏账的价值陷阱，必须用逾期/拨备交叉验证",
        """    <!-- Left: PB-ROE Scatter Chart -->
    <rect x="32" y="76" width="466" height="332" rx="12" fill="#0f172a" stroke="#1e293b"/>
    <text x="50" y="102" fill="#38bdf8" font-size="14" font-weight="700">A 股三类典型银行 PB-ROE 定价坐标（理论拟合带）</text>
    <line x1="80" y1="336" x2="466" y2="336" stroke="#475569" stroke-width="1.5"/>
    <line x1="80" y1="126" x2="80" y2="336" stroke="#475569" stroke-width="1.5"/>
    <text x="466" y="356" text-anchor="end" fill="#94a3b8" font-size="11">加权平均 ROE（%）→</text>
    <text x="74" y="122" text-anchor="end" fill="#94a3b8" font-size="11">PB</text>

    <!-- Diagonal Fair Value Band -->
    <polygon points="104,322 440,140 440,188 104,336" fill="#10b981" fill-opacity="0.14"/>
    <line x1="104" y1="329" x2="440" y2="164" stroke="#10b981" stroke-width="1.8" stroke-dasharray="5,4"/>
    <text x="328" y="236" fill="#34d399" font-size="10.5" font-weight="600">PB = (ROE−g)/(r−g) 合理带</text>

    <!-- Bubbles -->
    <circle cx="386" cy="180" r="14" fill="#10b981" fill-opacity="0.85" stroke="#ecfdf5" stroke-width="2"/>
    <text x="386" y="156" text-anchor="middle" fill="#34d399" font-size="12" font-weight="700">零售标杆（如招行）</text>
    <text x="386" y="207" text-anchor="middle" fill="#cbd5e1" font-size="10.5">ROE ~15% · 拨备 &gt;430% · ~1.0x PB</text>

    <circle cx="242" cy="252" r="15" fill="#38bdf8" fill-opacity="0.82" stroke="#e0f2fe" stroke-width="2"/>
    <text x="242" y="229" text-anchor="middle" fill="#38bdf8" font-size="12" font-weight="700">国有四大行（工建农中）</text>
    <text x="242" y="280" text-anchor="middle" fill="#cbd5e1" font-size="10.5">ROE ~10.5% · 股息 5.5%+ · ~0.6x PB</text>

    <circle cx="144" cy="312" r="13" fill="#ef4444" fill-opacity="0.82" stroke="#fecaca" stroke-width="2"/>
    <text x="164" y="308" fill="#f87171" font-size="12" font-weight="700">高风险区域行</text>
    <text x="164" y="325" fill="#fca5a5" font-size="10.5">表面 0.4x PB，实含隐性坏账陷阱</text>

    <rect x="50" y="366" width="430" height="32" rx="6" fill="#111827"/>
    <text x="265" y="386" text-anchor="middle" fill="#fbbf24" font-size="11.5">警示：2021 年 2.1x PB 买招行照样腰斩——好银行也不能无视 PB 上沿！</text>

    <!-- Right: 5 Bank Red-Flag Gates -->
    <rect x="516" y="76" width="412" height="332" rx="12" fill="#0f172a" stroke="#ef4444" stroke-width="1.4"/>
    <text x="534" y="102" fill="#f87171" font-size="14" font-weight="700">银行股专属五道排雷安检门（10 分钟核完）</text>

    <rect x="534" y="118" width="376" height="48" rx="8" fill="#2b1215" stroke="#ef4444" stroke-opacity="0.6"/>
    <text x="548" y="138" fill="#fca5a5" font-size="12" font-weight="700">门 1：逾期 90 天以上贷款 ÷ 不良贷款 &gt; 100%</text>
    <text x="548" y="156" fill="#cbd5e1" font-size="11">红灯！说明连逾期超 3 个月的贷款都没计入不良，报表粉饰严重</text>

    <rect x="534" y="174" width="376" height="48" rx="8" fill="#1e1b10" stroke="#f59e0b" stroke-opacity="0.6"/>
    <text x="548" y="194" fill="#fcd34d" font-size="12" font-weight="700">门 2：关注类 + 重组贷款占比 &gt; 3.5% 且抬头</text>
    <text x="548" y="212" fill="#cbd5e1" font-size="11">关注类是不良贷款的蓄水池，往往提前 1–2 年暴露真实资产恶化</text>

    <rect x="534" y="230" width="376" height="48" rx="8" fill="#111827" stroke="#334155"/>
    <text x="548" y="250" fill="#34d399" font-size="12" font-weight="700">门 3：拨备覆盖率（安全 &gt;250% · 红灯 &lt;160%）</text>
    <text x="548" y="268" fill="#cbd5e1" font-size="11">警惕靠“释放拨备反哺利润”的虚假业绩增长</text>

    <rect x="534" y="286" width="376" height="48" rx="8" fill="#111827" stroke="#334155"/>
    <text x="548" y="306" fill="#38bdf8" font-size="12" font-weight="700">门 4：地产开发贷 + 弱资质地方城投非标集中度</text>
    <text x="548" y="324" fill="#cbd5e1" font-size="11">单一行业/弱县城投暴露过高极易在区域信用收缩期连环爆雷</text>

    <rect x="534" y="342" width="376" height="48" rx="8" fill="#111827" stroke="#334155"/>
    <text x="548" y="362" fill="#c084fc" font-size="12" font-weight="700">门 5：核心一级资本充足率 &lt; 8.5%（防配股摊薄）</text>
    <text x="548" y="380" fill="#cbd5e1" font-size="11">边分红 5% 边折价 20% 配股融资，股东实为左手倒右手</text>""",
    )

    # 28. 案例解剖 6：硬科技与亏损期创新药估值实战
    svgs["biotech-rnpv-pipeline.svg"] = svg_wrap(
        "亏损期成长股理性定价双引擎：创新药 rNPV 管线漏斗 × SaaS 40 法则",
        "PE 失效不等于可以闭眼讲故事！先查「现金跑道 &gt;3 年」生存底线，再用概率折现与终局毛利率反推真实估值",
        """    <!-- Left: Biotech rNPV Funnel -->
    <rect x="32" y="76" width="446" height="332" rx="12" fill="#0f172a" stroke="#a855f7" stroke-width="1.5"/>
    <text x="50" y="102" fill="#c084fc" font-size="14" font-weight="700">引擎 A：未盈利创新药（18A）rNPV 临床成功概率漏斗</text>
    <text x="50" y="122" fill="#94a3b8" font-size="11.5">管线 rNPV = 峰期销售估值 × 临床成功概率 (PoS) − 剩余研发投入</text>

    <rect x="52" y="138" width="406" height="40" rx="8" fill="#2b1215" stroke="#ef4444"/>
    <text x="255" y="163" text-anchor="middle" fill="#fecaca" font-size="12.5" font-weight="700">临床 I 期（安全性）：综合上市成功率 PoS ≈ 10%–15%</text>

    <rect x="86" y="188" width="338" height="40" rx="8" fill="#1e1b10" stroke="#f59e0b"/>
    <text x="255" y="213" text-anchor="middle" fill="#fde68a" font-size="12.5" font-weight="700">临床 II 期（初步疗效）：PoS ≈ 25%–35%</text>

    <rect x="120" y="238" width="270" height="40" rx="8" fill="#172033" stroke="#38bdf8"/>
    <text x="255" y="263" text-anchor="middle" fill="#e0f2fe" font-size="12.5" font-weight="700">临床 III 期（确证大样本）：PoS ≈ 55%–65%</text>

    <rect x="154" y="288" width="202" height="40" rx="8" fill="#0d221c" stroke="#10b981" stroke-width="1.6"/>
    <text x="255" y="313" text-anchor="middle" fill="#6ee7b7" font-size="12.5" font-weight="800">NDA 获批上市 / 出海 BD 放量</text>

    <rect x="52" y="340" width="406" height="54" rx="8" fill="#111827" stroke="#334155"/>
    <text x="66" y="362" fill="#fbbf24" font-size="11.5" font-weight="700">排雷红线 1：先算现金跑道 = 非受限现金 ÷ 年烧钱额</text>
    <text x="66" y="382" fill="#cbd5e1" font-size="10.5">跑道 &lt;1.5 年极易被迫地板价配售；优选 EV 低于管线 rNPV 错杀机会</text>

    <!-- Right: SaaS & Hard Tech Rule of 40 + Implied Steady PE -->
    <rect x="496" y="76" width="432" height="332" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="514" y="102" fill="#38bdf8" font-size="14" font-weight="700">引擎 B：软件 SaaS / 硬科技——终局 PE 与 Rule of 40</text>
    <text x="514" y="122" fill="#94a3b8" font-size="11.5">同样 8 倍 EV/Sales，毛利率不同导致隐含稳态 PE 相差 4 倍！</text>

    <rect x="514" y="138" width="396" height="72" rx="10" fill="#0d221c" stroke="#10b981"/>
    <text x="530" y="160" fill="#34d399" font-size="12.5" font-weight="700">✅ 真标准化软件/芯片龙头（毛利 80%+ → 稳态净利 28%）</text>
    <text x="530" y="182" fill="#e2e8f0" font-size="12">8x EV/Sales ÷ 28% = 隐含稳态 PE 仅 28.6x</text>
    <text x="530" y="200" fill="#6ee7b7" font-size="11">叠加 Rule of 40（营收增速 + FCF率 &gt; 40%）→ 优质复利成长</text>

    <rect x="514" y="220" width="396" height="72" rx="10" fill="#2b1215" stroke="#ef4444"/>
    <text x="530" y="242" fill="#f87171" font-size="12.5" font-weight="700">❌ 披科技外衣的项目外包商（毛利 30% → 稳态净利 7%）</text>
    <text x="530" y="264" fill="#e2e8f0" font-size="12">8x EV/Sales ÷ 7% = 隐含稳态 PE 高达 114x（严重泡沫！）</text>
    <text x="530" y="282" fill="#fca5a5" font-size="11">若 Rule of 40 &lt; 20% 且研发资本化率 ≥40%，坚决避开伪科技</text>

    <rect x="514" y="306" width="396" height="88" rx="10" fill="#1e1b10" stroke="#f59e0b"/>
    <text x="530" y="330" fill="#fbbf24" font-size="12.5" font-weight="700">排雷红线 2：研发费用化政策 &amp; 存货周期二阶导</text>
    <text x="530" y="352" fill="#e2e8f0" font-size="11.5">• 优质龙头（如迈瑞/海外大厂）90%+ 研发当期直接费用化</text>
    <text x="530" y="372" fill="#cbd5e1" font-size="11.5">• 警惕靠把研发塞进“开发支出”制造扭亏假象，并紧盯下游去库拐点</text>""",
    )

    return svgs


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    svgs = {**build_batch_1_2(), **build_batch_3_5()}
    for name, content in svgs.items():
        (OUT_DIR / name).write_text(content, encoding="utf-8")
    print(f"Generated {len(svgs)} SVGs in {OUT_DIR}")


if __name__ == "__main__":
    main()
