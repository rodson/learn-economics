<script setup lang="ts">
import { computed, ref } from 'vue'

const activeTab = ref<'dcf' | 'margin' | 'hk' | 'position' | 'redflag'>('dcf')

// 1. Reverse DCF
const ev = ref(100)
const fcf0 = ref(2.5)
const wacc = ref(10)
const exitMult = ref(15)
const years = ref(10)

const reverseDcf = computed(() => {
  const target = Math.max(ev.value, 0.01)
  const baseFcf = Math.max(fcf0.value, 0.001)
  const r = Math.max(wacc.value, 0.1) / 100
  const m = Math.max(exitMult.value, 1)
  const n = Math.min(Math.max(Math.round(years.value), 1), 20)

  const calcPv = (g: number) => {
    let pvFlow = 0
    let fcf = baseFcf
    for (let t = 1; t <= n; t++) {
      fcf *= 1 + g
      pvFlow += fcf / Math.pow(1 + r, t)
    }
    const pvTerminal = (fcf * m) / Math.pow(1 + r, n)
    return { pv: pvFlow + pvTerminal, pvFlow, pvTerminal, finalFcf: fcf }
  }

  let lo = -0.5
  let hi = 2.0
  for (let i = 0; i < 80; i++) {
    const mid = (lo + hi) / 2
    if (calcPv(mid).pv < target) lo = mid
    else hi = mid
  }
  const g = (lo + hi) / 2
  const res = calcPv(g)
  const multiple = res.finalFcf / baseFcf
  const currentMult = target / baseFcf
  let comment = '中性合理区间，结合护城河与行业空间核验。'
  if (g < 0.08) comment = '隐含增速偏保守，若生意稳定具备较好安全边际。'
  else if (g >= 0.18) comment = '隐含增速极高，需要极强复利坡道，警惕透支与戴维斯双杀。'
  return {
    gPct: (g * 100).toFixed(2),
    finalFcf: res.finalFcf.toFixed(2),
    multiple: multiple.toFixed(2),
    currentMult: currentMult.toFixed(1),
    pvFlowShare: ((res.pvFlow / res.pv) * 100).toFixed(1),
    pvTermShare: ((res.pvTerminal / res.pv) * 100).toFixed(1),
    comment
  }
})

// 2. Margin & Volatility Drag
const equity = ref(100)
const debt = ref(100)
const marginRate = ref(6.5)
const warnRatio = ref(150)
const forceRatio = ref(130)

const marginCalc = computed(() => {
  const eq = Math.max(equity.value, 1)
  const db = Math.max(debt.value, 0)
  const total = eq + db
  const leverage = total / eq
  const initRatio = db > 0 ? (total / db) * 100 : Infinity
  const warnVal = db * (warnRatio.value / 100)
  const forceVal = db * (forceRatio.value / 100)
  const dropToWarn = db > 0 ? Math.max(0, ((total - warnVal) / total) * 100) : 100
  const dropToForce = db > 0 ? Math.max(0, ((total - forceVal) / total) * 100) : 100
  const equityLeftAtForce = Math.max(0, forceVal - db)
  const equityLossAtForce = db > 0 ? ((eq - equityLeftAtForce) / eq) * 100 : 0
  const annualInterest = db * (marginRate.value / 100)
  const volDragMult = leverage * leverage
  return {
    total: total.toFixed(1),
    leverage: leverage.toFixed(2),
    initRatio: Number.isFinite(initRatio) ? `${initRatio.toFixed(0)}%` : '无负债（∞）',
    dropToWarn: db > 0 ? `${dropToWarn.toFixed(1)}%` : '不会触发',
    dropToForce: db > 0 ? `${dropToForce.toFixed(1)}%` : '不会触发',
    equityLossAtForce: db > 0 ? `${equityLossAtForce.toFixed(1)}%` : '0.0%',
    annualInterest: annualInterest.toFixed(2),
    volDragMult: volDragMult.toFixed(2)
  }
})

// 3. HK Stock Connect After-Tax Yield & AH Premium
const aPrice = ref(6.0)
const hPriceHkd = ref(5.0)
const fxRate = ref(0.92)
const dpsCny = ref(0.36)
const hkTaxType = ref<20 | 28>(20)

const hkCalc = computed(() => {
  const hPriceCny = Math.max(hPriceHkd.value * fxRate.value, 0.01)
  const aP = Math.max(aPrice.value, 0.01)
  const ahPremium = ((aP / hPriceCny) - 1) * 100
  const aYield = (dpsCny.value / aP) * 100
  const hGrossYield = (dpsCny.value / hPriceCny) * 100
  const hNetYield = hGrossYield * (1 - hkTaxType.value / 100)
  const spread = hNetYield - aYield
  const breakevenPremium = ((1 / (1 - hkTaxType.value / 100)) - 1) * 100
  const verdict =
    spread > 0.5
      ? '港股通税后股息显著占优（仍需综合考量汇率波动与港股流动性）'
      : spread >= -0.2
        ? '两地税后股息接近打平，优先考虑持仓便利度与汇率敞口'
        : 'A 股持股满 1 年免税后反而更划算，无需为名义高息去交红利税'
  return {
    hPriceCny: hPriceCny.toFixed(2),
    ahPremium: ahPremium.toFixed(1),
    aYield: aYield.toFixed(2),
    hGrossYield: hGrossYield.toFixed(2),
    hNetYield: hNetYield.toFixed(2),
    spread: (spread >= 0 ? '+' : '') + spread.toFixed(2),
    breakevenPremium: breakevenPremium.toFixed(1),
    verdict
  }
})

// 4. Risk-based Position Sizing & Half-Kelly
const account = ref(200000)
const riskPct = ref(1.5)
const entryPrice = ref(20.0)
const stopPrice = ref(18.0)

const winRate = ref(55)
const payOff = ref(1.6)

const posCalc = computed(() => {
  const maxRisk = account.value * (riskPct.value / 100)
  const riskPerShare = Math.max(entryPrice.value - stopPrice.value, 0.01)
  const rawShares = maxRisk / riskPerShare
  const aShareLots = Math.floor(rawShares / 100) * 100
  const posAmount = aShareLots * entryPrice.value
  const posPct = account.value > 0 ? (posAmount / account.value) * 100 : 0
  const actualRisk = aShareLots * riskPerShare

  const p = Math.min(Math.max(winRate.value / 100, 0), 1)
  const q = 1 - p
  const b = Math.max(payOff.value, 0.01)
  const fullKelly = p - q / b
  const halfKelly = fullKelly / 2
  return {
    maxRisk: maxRisk.toFixed(0),
    riskPerShare: riskPerShare.toFixed(2),
    aShareLots,
    posAmount: posAmount.toFixed(0),
    posPct: posPct.toFixed(1),
    actualRisk: actualRisk.toFixed(0),
    fullKellyPct: fullKelly > 0 ? `${(fullKelly * 100).toFixed(1)}%` : '0%（负期望，不应下注）',
    halfKellyPct: halfKelly > 0 ? `${(halfKelly * 100).toFixed(1)}%` : '0%'
  }
})

// 5. Annual Report Financial Red-Flag Screener
type FlagLevel = 'green' | 'yellow' | 'red'

const vatBase = ref<1.13 | 1.06 | 1.0>(1.13)
const revenue = ref(100)
const cashFromSales = ref(112)
const netProfit = ref(15)
const coreProfit = ref(14.2)
const ocf = ref(17.5)
const cashBal = ref(42)
const interestDebt = ref(8)
const interestIncome = ref(0.95)
const interestExpense = ref(0.32)
const goodwill = ref(4)
const netEquity = ref(85)
const revGrowth = ref(12)
const arGrowth = ref(9)
const auditOpinion = ref<'clean' | 'emphasis' | 'qualified'>('clean')

const applyRedFlagPreset = (preset: 'healthy' | 'cash_debt_trap' | 'goodwill_bloat') => {
  if (preset === 'healthy') {
    vatBase.value = 1.13
    revenue.value = 100
    cashFromSales.value = 112
    netProfit.value = 15
    coreProfit.value = 14.2
    ocf.value = 17.5
    cashBal.value = 42
    interestDebt.value = 8
    interestIncome.value = 0.95
    interestExpense.value = 0.32
    goodwill.value = 4
    netEquity.value = 85
    revGrowth.value = 12
    arGrowth.value = 9
    auditOpinion.value = 'clean'
  } else if (preset === 'cash_debt_trap') {
    vatBase.value = 1.13
    revenue.value = 120
    cashFromSales.value = 96
    netProfit.value = 14
    coreProfit.value = 12
    ocf.value = 6.5
    cashBal.value = 68
    interestDebt.value = 55
    interestIncome.value = 0.35
    interestExpense.value = 3.8
    goodwill.value = 12
    netEquity.value = 90
    revGrowth.value = 15
    arGrowth.value = 48
    auditOpinion.value = 'emphasis'
  } else {
    vatBase.value = 1.06
    revenue.value = 80
    cashFromSales.value = 78
    netProfit.value = 10
    coreProfit.value = 4.5
    ocf.value = 7.2
    cashBal.value = 15
    interestDebt.value = 28
    interestIncome.value = 0.25
    interestExpense.value = 1.4
    goodwill.value = 38
    netEquity.value = 80
    revGrowth.value = 8
    arGrowth.value = 26
    auditOpinion.value = 'clean'
  }
}

const redFlagResult = computed(() => {
  const rev = Math.max(revenue.value, 0.01)
  const np = netProfit.value
  const eq = Math.max(netEquity.value, 0.01)

  const cashToRev = cashFromSales.value / rev
  const ocfToNp = np > 0 ? ocf.value / np : -1
  const coreRatio = np > 0 ? (coreProfit.value / np) * 100 : 0
  const cashYield = cashBal.value > 0 ? (interestIncome.value / cashBal.value) * 100 : 0
  const debtCost = interestDebt.value > 0 ? (interestExpense.value / interestDebt.value) * 100 : 0
  const goodwillPct = (goodwill.value / eq) * 100
  const arDiff = arGrowth.value - revGrowth.value

  const items: Array<{ name: string; value: string; level: FlagLevel; detail: string }> = []

  // 1. Audit opinion
  if (auditOpinion.value === 'qualified') {
    items.push({
      name: '1. 审计意见（一票否决）',
      value: '非标审计意见',
      level: 'red',
      detail: '保留/否定/无法表示意见直接触及排雷红线，原则上一票否决。'
    })
  } else if (auditOpinion.value === 'emphasis') {
    items.push({
      name: '1. 审计意见',
      value: '带强调事项段',
      level: 'yellow',
      detail: '需重点精读「关键审计事项」与持续经营/资金占用提示。'
    })
  } else {
    items.push({
      name: '1. 审计意见',
      value: '标准无保留',
      level: 'green',
      detail: '基础体检通过，仍需核对是否频繁更换会计师事务所。'
    })
  }

  // 2. Cash collection ratio vs VAT baseline
  const vatRef = vatBase.value
  let revLevel: FlagLevel = 'green'
  let revDetail = `对比行业含税基准 ${vatRef.toFixed(2)}，营收回款扎实。`
  if (cashToRev < vatRef - 0.2) {
    revLevel = 'red'
    revDetail = `显著低于含税基准 ${vatRef.toFixed(2)}，警惕放宽账期压货或虚增收入。`
  } else if (cashToRev < vatRef - 0.08) {
    revLevel = 'yellow'
    revDetail = `略低于含税基准 ${vatRef.toFixed(2)}，需排查票据贴现或应收账款增加。`
  }
  items.push({
    name: '2. 营收收现比（销售收现 / 营收）',
    value: cashToRev.toFixed(2),
    level: revLevel,
    detail: revDetail
  })

  // 3. OCF / Net Profit
  let ocfLevel: FlagLevel = 'green'
  let ocfDetail = '经营现金流充分覆盖净利润，盈利含金量高。'
  if (np <= 0 || ocfToNp < 0.7) {
    ocfLevel = 'red'
    ocfDetail = np <= 0 ? '净利润为负，无法靠常规净现比验证盈利质量。' : '净现比低于 0.7，存在显著“纸面富贵”风险。'
  } else if (ocfToNp < 0.95) {
    ocfLevel = 'yellow'
    ocfDetail = '净现比介于 0.7–0.95，需结合扩张期营运资金占用连续观察 3 年。'
  }
  items.push({
    name: '3. 净现比（经营现金流 / 净利润）',
    value: np > 0 ? ocfToNp.toFixed(2) : 'N/A',
    level: ocfLevel,
    detail: ocfDetail
  })

  // 4. Core profit ratio
  let coreLevel: FlagLevel = 'green'
  let coreDetail = '利润几乎全部来自主业经营，非经常性水分少。'
  if (np <= 0 || coreRatio < 60) {
    coreLevel = 'red'
    coreDetail = '扣非占比低于 60%，利润高度依赖政府补助、卖资产或投资收益。'
  } else if (coreRatio < 85) {
    coreLevel = 'yellow'
    coreDetail = '存在一定非经常性损益，估值时务必以扣非净利润为准。'
  }
  items.push({
    name: '4. 扣非含金量（扣非 / 归母净利）',
    value: np > 0 ? `${coreRatio.toFixed(1)}%` : 'N/A',
    level: coreLevel,
    detail: coreDetail
  })

  // 5. High cash + High debt trap
  const isDoubleHigh = cashBal.value > 0 && interestDebt.value >= cashBal.value * 0.6 && interestDebt.value >= netEquity.value * 0.25
  const yieldMismatch = isDoubleHigh && (cashYield < 1.0 || debtCost - cashYield > 3.5)
  let cdLevel: FlagLevel = 'green'
  let cdDetail = `现金收益 ${cashYield.toFixed(2)}% / 债务成本 ${debtCost.toFixed(2)}%，未见典型存贷双高异象。`
  if (yieldMismatch) {
    cdLevel = 'red'
    cdDetail = `典型「存贷双高」高危信号：账面现金 ¥${cashBal.value} 亿但存款收益率仅 ${cashYield.toFixed(2)}%，却以 ${debtCost.toFixed(2)}% 成本大额借债！`
  } else if (isDoubleHigh) {
    cdLevel = 'yellow'
    cdDetail = `货币资金与有息负债同时偏高，需核查受限资金、子公司留存或境外资金归集障碍。`
  }
  items.push({
    name: '5. 存贷双高体检（存款收益 vs 融资成本）',
    value: `${cashYield.toFixed(2)}% / ${debtCost.toFixed(2)}%`,
    level: cdLevel,
    detail: cdDetail
  })

  // 6. Goodwill / Equity
  let gwLevel: FlagLevel = 'green'
  let gwDetail = '商誉占比可控，并购爆雷敞口低。'
  if (goodwillPct >= 30) {
    gwLevel = 'red'
    gwDetail = '商誉占净资产 ≥ 30% 红线，一旦收购标的业绩失速极易引发巨额减值洗澡。'
  } else if (goodwillPct >= 15) {
    gwLevel = 'yellow'
    gwDetail = '商誉占净资产 15%–30%，需持续跟踪并购子公司对赌期后真实盈利。'
  }
  items.push({
    name: '6. 商誉占净资产比例',
    value: `${goodwillPct.toFixed(1)}%`,
    level: gwLevel,
    detail: gwDetail
  })

  // 7. AR growth vs Revenue growth
  let arLevel: FlagLevel = 'green'
  let arDetail = '应收账款增速与营收匹配，下游回款信用稳定。'
  if (arDiff > 20) {
    arLevel = 'red'
    arDetail = `应收增速领先营收 ${arDiff.toFixed(1)} 个百分点，高度警惕赊销冲业绩与坏账风险。`
  } else if (arDiff > 10) {
    arLevel = 'yellow'
    arDetail = `应收增速快于营收 ${arDiff.toFixed(1)} 个百分点，需核查账龄结构与前五大客户变化。`
  }
  items.push({
    name: '7. 应收增速 − 营收增速',
    value: `${arDiff >= 0 ? '+' : ''}${arDiff.toFixed(1)} pct`,
    level: arLevel,
    detail: arDetail
  })

  const redCount = items.filter((i) => i.level === 'red').length
  const yellowCount = items.filter((i) => i.level === 'yellow').length

  let overallLevel: FlagLevel = 'green'
  let overallTitle = '绿灯 · 财报基础质量健康'
  let overallDesc = '核心现金流与资产负债表未见明显排雷项，可进入商业模式、护城河与反向估值阶段。'
  if (redCount > 0) {
    overallLevel = 'red'
    overallTitle = `红灯 · 命中 ${redCount} 项高危排雷红线`
    overallDesc = '存在显著财务质量或造假/减值隐患；除非你能用行业特殊逻辑逐条证伪，否则建议直接一票否决。'
  } else if (yellowCount > 0) {
    overallLevel = 'yellow'
    overallTitle = `黄灯 · 发现 ${yellowCount} 项需重点深挖信号`
    overallDesc = '未触发致命红线，但需结合连续 3–5 年年报附注进一步核查异常科目成因。'
  }

  return { items, redCount, yellowCount, overallLevel, overallTitle, overallDesc }
})
</script>

<template>
  <div class="calc-wrap">
    <div class="calc-tabs">
      <button :class="{ active: activeTab === 'dcf' }" @click="activeTab = 'dcf'">1. 反向估值 (Reverse DCF)</button>
      <button :class="{ active: activeTab === 'margin' }" @click="activeTab = 'margin'">2. 两融强平与杠杆磨损</button>
      <button :class="{ active: activeTab === 'hk' }" @click="activeTab = 'hk'">3. 港股通税后股息 & AH 溢价</button>
      <button :class="{ active: activeTab === 'position' }" @click="activeTab = 'position'">4. 以损定仓 & 半凯利</button>
      <button :class="{ active: activeTab === 'redflag' }" @click="activeTab = 'redflag'">5. 年报财务排雷体检器</button>
    </div>

    <!-- Tab 1: Reverse DCF -->
    <div v-if="activeTab === 'dcf'" class="calc-panel">
      <div class="calc-grid">
        <label>当前企业价值 EV（亿元）<input v-model.number="ev" type="number" step="5" min="1" /></label>
        <label>当年自由现金流 FCF（亿元）<input v-model.number="fcf0" type="number" step="0.5" min="0.1" /></label>
        <label>要求年化回报 / WACC（%）<input v-model.number="wacc" type="number" step="0.5" min="3" max="25" /></label>
        <label>第 N 年退出 FCF 倍数（x）<input v-model.number="exitMult" type="number" step="1" min="5" max="40" /></label>
        <label>预测年限 N（年）<input v-model.number="years" type="number" step="1" min="3" max="15" /></label>
      </div>
      <div class="calc-results">
        <div class="metric highlight">
          <span>市场隐含未来 {{ years }} 年 FCF 年化增速</span>
          <strong>{{ reverseDcf.gPct }}%</strong>
        </div>
        <div class="metric">
          <span>当前 EV / FCF 倍数</span>
          <strong>{{ reverseDcf.currentMult }}x</strong>
        </div>
        <div class="metric">
          <span>第 {{ years }} 年需达到的 FCF</span>
          <strong>{{ reverseDcf.finalFcf }} 亿元（翻 {{ reverseDcf.multiple }} 倍）</strong>
        </div>
        <div class="metric">
          <span>现值结构（前 {{ years }} 年 / 终值）</span>
          <strong>{{ reverseDcf.pvFlowShare }}% / {{ reverseDcf.pvTermShare }}%</strong>
        </div>
      </div>
      <p class="calc-note"><strong>商业翻译：</strong>{{ reverseDcf.comment }}</p>
    </div>

    <!-- Tab 2: Margin -->
    <div v-if="activeTab === 'margin'" class="calc-panel">
      <div class="calc-grid">
        <label>自有本金（万元）<input v-model.number="equity" type="number" step="10" min="1" /></label>
        <label>融资借入金额（万元）<input v-model.number="debt" type="number" step="10" min="0" /></label>
        <label>融资年化利率（%）<input v-model.number="marginRate" type="number" step="0.2" min="0" max="15" /></label>
        <label>警戒维保比例（%）<input v-model.number="warnRatio" type="number" step="5" min="110" max="200" /></label>
        <label>强平维保比例（%）<input v-model.number="forceRatio" type="number" step="5" min="105" max="180" /></label>
      </div>
      <div class="calc-results">
        <div class="metric">
          <span>总持仓 / 名义杠杆</span>
          <strong>{{ marginCalc.total }} 万（{{ marginCalc.leverage }}x）</strong>
        </div>
        <div class="metric">
          <span>初始维持担保比例</span>
          <strong>{{ marginCalc.initRatio }}</strong>
        </div>
        <div class="metric danger">
          <span>股价下跌多少触发强平线</span>
          <strong>−{{ marginCalc.dropToForce }}</strong>
        </div>
        <div class="metric danger">
          <span>触发强平时自有本金已亏</span>
          <strong>−{{ marginCalc.equityLossAtForce }}</strong>
        </div>
        <div class="metric">
          <span>每年刚性融资利息</span>
          <strong>{{ marginCalc.annualInterest }} 万元/年</strong>
        </div>
        <div class="metric">
          <span>波动率拖累（½σ²）放大倍数</span>
          <strong>{{ marginCalc.volDragMult }} 倍</strong>
        </div>
      </div>
      <p class="calc-note"><strong>风控提示：</strong>下跌 {{ marginCalc.dropToWarn }} 即触发 {{ warnRatio }}% 警戒线；若未及时补仓，跌至 −{{ marginCalc.dropToForce }} 时将面临券商底部强平。</p>
    </div>

    <!-- Tab 3: HK Stock Connect -->
    <div v-if="activeTab === 'hk'" class="calc-panel">
      <div class="calc-grid">
        <label>A 股现价（人民币元）<input v-model.number="aPrice" type="number" step="0.1" min="0.1" /></label>
        <label>H 股现价（港元）<input v-model.number="hPriceHkd" type="number" step="0.1" min="0.1" /></label>
        <label>港元兑人民币汇率<input v-model.number="fxRate" type="number" step="0.01" min="0.5" max="1.2" /></label>
        <label>每股年度分红（人民币元）<input v-model.number="dpsCny" type="number" step="0.02" min="0" /></label>
        <label>
          港股通红利税率
          <select v-model.number="hkTaxType">
            <option :value="20">H 股（20% 红利税）</option>
            <option :value="28">部分红筹股（28% 综合红利税）</option>
          </select>
        </label>
      </div>
      <div class="calc-results">
        <div class="metric">
          <span>H 股折合人民币 / A/H 溢价率</span>
          <strong>¥{{ hkCalc.hPriceCny }}（溢价 {{ hkCalc.ahPremium }}%）</strong>
        </div>
        <div class="metric">
          <span>A 股税后股息率（持股 &gt; 1 年）</span>
          <strong>{{ hkCalc.aYield }}%</strong>
        </div>
        <div class="metric">
          <span>港股通税前名义股息率</span>
          <strong>{{ hkCalc.hGrossYield }}%</strong>
        </div>
        <div class="metric highlight">
          <span>港股通扣除 {{ hkTaxType }}% 税后股息率</span>
          <strong>{{ hkCalc.hNetYield }}%（差值 {{ hkCalc.spread }}%）</strong>
        </div>
      </div>
      <p class="calc-note"><strong>结论（税后打平溢价线 {{ hkCalc.breakevenPremium }}%）：</strong>{{ hkCalc.verdict }}</p>
    </div>

    <!-- Tab 4: Position Sizing & Half-Kelly -->
    <div v-if="activeTab === 'position'" class="calc-panel">
      <div class="calc-grid">
        <label>账户总资金（元）<input v-model.number="account" type="number" step="10000" min="1000" /></label>
        <label>单笔最大允许亏损（%）<input v-model.number="riskPct" type="number" step="0.5" min="0.2" max="5" /></label>
        <label>计划买入价（元）<input v-model.number="entryPrice" type="number" step="0.5" min="0.1" /></label>
        <label>预设止损价（元）<input v-model.number="stopPrice" type="number" step="0.5" min="0.05" /></label>
      </div>
      <div class="calc-results">
        <div class="metric highlight">
          <span>建议买入股数（A 股 100 股整手）</span>
          <strong>{{ posCalc.aShareLots }} 股</strong>
        </div>
        <div class="metric">
          <span>对应建仓金额 / 占总资金比例</span>
          <strong>¥{{ posCalc.posAmount }}（{{ posCalc.posPct }}%）</strong>
        </div>
        <div class="metric">
          <span>触发止损实际亏损额（预算 ¥{{ posCalc.maxRisk }}）</span>
          <strong>¥{{ posCalc.actualRisk }}（每股风险 ¥{{ posCalc.riskPerShare }}）</strong>
        </div>
      </div>
      <hr class="calc-divider" />
      <div class="calc-grid">
        <label>策略历史胜率 p（%）<input v-model.number="winRate" type="number" step="1" min="1" max="99" /></label>
        <label>策略平均盈亏比 b（赚/亏）<input v-model.number="payOff" type="number" step="0.1" min="0.1" max="10" /></label>
      </div>
      <div class="calc-results">
        <div class="metric">
          <span>满凯利最优下注上限 f*</span>
          <strong>{{ posCalc.fullKellyPct }}</strong>
        </div>
        <div class="metric highlight">
          <span>实战推荐「半凯利」上限（保留 75% 复利、降 75% 方差）</span>
          <strong>{{ posCalc.halfKellyPct }}</strong>
        </div>
      </div>
    </div>

    <!-- Tab 5: Financial Red-Flag Screener -->
    <div v-if="activeTab === 'redflag'" class="calc-panel">
      <div class="preset-bar">
        <span>一键载入教学样本：</span>
        <button type="button" @click="applyRedFlagPreset('healthy')">✅ 健康制造白马</button>
        <button type="button" @click="applyRedFlagPreset('cash_debt_trap')">🚨 存贷双高暴雷样本</button>
        <button type="button" @click="applyRedFlagPreset('goodwill_bloat')">⚠️ 高商誉+利润虚胖样本</button>
      </div>
      <div class="calc-grid">
        <label>
          行业增值税基准
          <select v-model.number="vatBase">
            <option :value="1.13">A 股制造/消费（13% 税率 → 1.13）</option>
            <option :value="1.06">A 股现代服务业（6% 税率 → 1.06）</option>
            <option :value="1.0">海外/免税行业（基准 1.00）</option>
          </select>
        </label>
        <label>
          审计意见类型
          <select v-model="auditOpinion">
            <option value="clean">标准无保留意见</option>
            <option value="emphasis">带强调事项段无保留</option>
            <option value="qualified">非标（保留/否定/无法表示）</option>
          </select>
        </label>
        <label>营业收入（亿元）<input v-model.number="revenue" type="number" step="5" min="0.1" /></label>
        <label>销售商品收到现金（亿元）<input v-model.number="cashFromSales" type="number" step="5" min="0" /></label>
        <label>归母净利润（亿元）<input v-model.number="netProfit" type="number" step="1" /></label>
        <label>扣非净利润（亿元）<input v-model.number="coreProfit" type="number" step="1" /></label>
        <label>经营活动现金流净额（亿元）<input v-model.number="ocf" type="number" step="1" /></label>
        <label>货币资金（亿元）<input v-model.number="cashBal" type="number" step="2" min="0" /></label>
        <label>有息负债合计（亿元）<input v-model.number="interestDebt" type="number" step="2" min="0" /></label>
        <label>年度利息收入（亿元）<input v-model.number="interestIncome" type="number" step="0.1" min="0" /></label>
        <label>年度利息费用（亿元）<input v-model.number="interestExpense" type="number" step="0.1" min="0" /></label>
        <label>商誉（亿元）<input v-model.number="goodwill" type="number" step="1" min="0" /></label>
        <label>归母净资产（亿元）<input v-model.number="netEquity" type="number" step="5" min="0.1" /></label>
        <label>营收同比增速（%）<input v-model.number="revGrowth" type="number" step="1" /></label>
        <label>应收账款同比增速（%）<input v-model.number="arGrowth" type="number" step="1" /></label>
      </div>

      <div class="verdict-banner" :class="redFlagResult.overallLevel">
        <strong>{{ redFlagResult.overallTitle }}</strong>
        <span>{{ redFlagResult.overallDesc }}</span>
      </div>

      <div class="redflag-grid">
        <div v-for="item in redFlagResult.items" :key="item.name" class="redflag-card" :class="item.level">
          <div class="rf-head">
            <span class="rf-name">{{ item.name }}</span>
            <strong class="rf-val">{{ item.value }}</strong>
          </div>
          <p class="rf-desc">{{ item.detail }}</p>
        </div>
      </div>
    </div>

    <div class="calc-footer-cta">
      <span>觉得这个工具顺手？欢迎去 GitHub 点个 ⭐ 收藏，或在 Discussions 提新工具需求</span>
      <a href="https://github.com/rodson/learn-economics" target="_blank" rel="noopener noreferrer">
        ⭐ Star Learn Economics
      </a>
    </div>
  </div>
</template>

<style scoped>
.calc-wrap {
  border: 1px solid var(--vp-c-divider);
  border-radius: 12px;
  padding: 18px;
  margin: 20px 0;
  background: var(--vp-c-bg-soft);
}
.calc-tabs {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 18px;
}
.calc-tabs button {
  padding: 8px 14px;
  border-radius: 8px;
  border: 1px solid var(--vp-c-divider);
  background: var(--vp-c-bg);
  color: var(--vp-c-text-2);
  font-size: 0.88rem;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.15s ease;
}
.calc-tabs button:hover {
  border-color: var(--vp-c-brand-1);
  color: var(--vp-c-brand-1);
}
.calc-tabs button.active {
  background: var(--vp-c-brand-1);
  border-color: var(--vp-c-brand-1);
  color: #ffffff;
}
.preset-bar {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  margin-bottom: 14px;
  font-size: 0.84rem;
  color: var(--vp-c-text-2);
}
.preset-bar button {
  padding: 5px 10px;
  border-radius: 6px;
  border: 1px solid var(--vp-c-divider);
  background: var(--vp-c-bg);
  color: var(--vp-c-text-1);
  font-size: 0.82rem;
  cursor: pointer;
  transition: border-color 0.15s ease;
}
.preset-bar button:hover {
  border-color: var(--vp-c-brand-1);
}
.calc-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(195px, 1fr));
  gap: 12px;
  margin-bottom: 16px;
}
.calc-grid label {
  display: flex;
  flex-direction: column;
  gap: 6px;
  font-size: 0.84rem;
  color: var(--vp-c-text-2);
}
.calc-grid input,
.calc-grid select {
  padding: 8px 10px;
  border-radius: 8px;
  border: 1px solid var(--vp-c-divider);
  background: var(--vp-c-bg);
  color: var(--vp-c-text-1);
  font-size: 0.94rem;
}
.calc-results {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
  gap: 12px;
}
.metric {
  background: var(--vp-c-bg);
  border: 1px solid var(--vp-c-divider);
  border-radius: 10px;
  padding: 12px 14px;
  display: flex;
  flex-direction: column;
  gap: 4px;
}
.metric span {
  font-size: 0.8rem;
  color: var(--vp-c-text-2);
}
.metric strong {
  font-size: 1.15rem;
  color: var(--vp-c-text-1);
}
.metric.highlight {
  border-color: var(--vp-c-brand-1);
  background: var(--vp-c-brand-soft);
}
.metric.highlight strong {
  color: var(--vp-c-brand-1);
}
.metric.danger {
  border-color: #ef4444;
  background: rgba(239, 68, 68, 0.08);
}
.metric.danger strong {
  color: #dc2626;
}
.dark .metric.danger strong {
  color: #f87171;
}
.verdict-banner {
  border-radius: 10px;
  padding: 14px 16px;
  margin-bottom: 14px;
  display: flex;
  flex-direction: column;
  gap: 4px;
  border: 1px solid var(--vp-c-divider);
}
.verdict-banner strong {
  font-size: 1rem;
}
.verdict-banner span {
  font-size: 0.86rem;
  color: var(--vp-c-text-2);
}
.verdict-banner.green {
  border-color: #10b981;
  background: rgba(16, 185, 129, 0.1);
}
.verdict-banner.green strong {
  color: #059669;
}
.dark .verdict-banner.green strong {
  color: #34d399;
}
.verdict-banner.yellow {
  border-color: #f59e0b;
  background: rgba(245, 158, 11, 0.12);
}
.verdict-banner.yellow strong {
  color: #d97706;
}
.dark .verdict-banner.yellow strong {
  color: #fbbf24;
}
.verdict-banner.red {
  border-color: #ef4444;
  background: rgba(239, 68, 68, 0.1);
}
.verdict-banner.red strong {
  color: #dc2626;
}
.dark .verdict-banner.red strong {
  color: #f87171;
}
.redflag-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: 10px;
}
.redflag-card {
  background: var(--vp-c-bg);
  border-radius: 10px;
  padding: 12px 14px;
  border: 1px solid var(--vp-c-divider);
  border-left-width: 4px;
}
.redflag-card.green {
  border-left-color: #10b981;
}
.redflag-card.yellow {
  border-left-color: #f59e0b;
}
.redflag-card.red {
  border-left-color: #ef4444;
}
.rf-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 8px;
}
.rf-name {
  font-size: 0.82rem;
  color: var(--vp-c-text-2);
}
.rf-val {
  font-size: 0.96rem;
  color: var(--vp-c-text-1);
}
.rf-desc {
  margin: 6px 0 0;
  font-size: 0.8rem;
  line-height: 1.45;
  color: var(--vp-c-text-2);
}
.calc-note {
  margin: 14px 0 0;
  font-size: 0.9rem;
  color: var(--vp-c-text-2);
}
.calc-divider {
  margin: 18px 0;
  border: none;
  border-top: 1px dashed var(--vp-c-divider);
}
.calc-footer-cta {
  margin-top: 18px;
  padding-top: 14px;
  border-top: 1px solid var(--vp-c-divider);
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  font-size: 0.84rem;
  color: var(--vp-c-text-2);
}
.calc-footer-cta a {
  padding: 5px 12px;
  border-radius: 8px;
  border: 1px solid var(--vp-c-brand-1);
  color: var(--vp-c-brand-1);
  font-weight: 600;
  text-decoration: none;
  transition: background 0.15s ease, color 0.15s ease;
}
.calc-footer-cta a:hover {
  background: var(--vp-c-brand-1);
  color: #ffffff;
}
</style>
