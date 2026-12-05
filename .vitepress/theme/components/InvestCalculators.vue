<script setup lang="ts">
import { computed, ref } from 'vue'

type TabId = 'dcf' | 'margin' | 'hk' | 'position' | 'redflag' | 'cb'

const props = withDefaults(
  defineProps<{
    defaultTab?: TabId
    singleMode?: boolean
    title?: string
  }>(),
  {
    defaultTab: 'dcf',
    singleMode: false,
    title: ''
  }
)

const activeTab = ref<TabId>(props.defaultTab)
const copyFeedback = ref('')
const exportFeedback = ref('')
const labelName = ref('')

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
  const ahPremium = (aP / hPriceCny - 1) * 100
  const aYield = (dpsCny.value / aP) * 100
  const hGrossYield = (dpsCny.value / hPriceCny) * 100
  const hNetYield = hGrossYield * (1 - hkTaxType.value / 100)
  const spread = hNetYield - aYield
  const breakevenPremium = (1 / (1 - hkTaxType.value / 100) - 1) * 100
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

// 5. Annual Report 8-Point Financial Red-Flag Screener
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
const cip = ref(6)
const fixedAssets = ref(45)
const rdCapRatio = ref(5)
const auditOpinion = ref<'clean' | 'emphasis' | 'qualified'>('clean')

const applyRedFlagPreset = (preset: 'healthy' | 'cash_debt_trap' | 'goodwill_bloat') => {
  if (preset === 'healthy') {
    labelName.value = '健康制造白马（教学样本）'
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
    cip.value = 6
    fixedAssets.value = 45
    rdCapRatio.value = 5
    auditOpinion.value = 'clean'
  } else if (preset === 'cash_debt_trap') {
    labelName.value = '康美/康得新式存贷双高（历史样本）'
    vatBase.value = 1.13
    revenue.value = 264.8
    cashFromSales.value = 212.0
    netProfit.value = 41.0
    coreProfit.value = 39.2
    ocf.value = 18.5
    cashBal.value = 341.5
    interestDebt.value = 228.0
    interestIncome.value = 2.6
    interestExpense.value = 12.8
    goodwill.value = 4.2
    netEquity.value = 320.0
    revGrowth.value = 22
    arGrowth.value = 54
    cip.value = 38.0
    fixedAssets.value = 52.0
    rdCapRatio.value = 18
    auditOpinion.value = 'emphasis'
  } else {
    labelName.value = '高商誉+研发资本化虚胖（教学样本）'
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
    cip.value = 24
    fixedAssets.value = 35
    rdCapRatio.value = 48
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
  const cipRatio = fixedAssets.value > 0 ? (cip.value / fixedAssets.value) * 100 : cip.value > 0 ? 100 : 0
  const rdCap = Math.max(0, rdCapRatio.value)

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
  const isDoubleHigh =
    cashBal.value > 0 && interestDebt.value >= cashBal.value * 0.6 && interestDebt.value >= netEquity.value * 0.25
  const yieldMismatch = isDoubleHigh && (cashYield < 1.0 || debtCost - cashYield > 3.5)
  let cdLevel: FlagLevel = 'green'
  let cdDetail = `现金收益 ${cashYield.toFixed(2)}% / 债务成本 ${debtCost.toFixed(2)}%，未见典型存贷双高异象。`
  if (yieldMismatch) {
    cdLevel = 'red'
    cdDetail = `典型「存贷双高」高危信号：账面现金 ¥${cashBal.value} 亿但隐含存款利率仅 ${cashYield.toFixed(2)}%，却以 ${debtCost.toFixed(2)}% 成本大额借债！`
  } else if (isDoubleHigh) {
    cdLevel = 'yellow'
    cdDetail = '货币资金与有息负债同时偏高，需核查受限资金、子公司留存或境外资金归集障碍。'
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

  // 8. Construction in Progress (CIP) & R&D Capitalization
  let cipLevel: FlagLevel = 'green'
  let cipDetail = `在建工程/固定资产 ${cipRatio.toFixed(1)}%，研发资本化率 ${rdCap.toFixed(1)}%，会计处理保守。`
  if (cipRatio >= 60 || rdCap >= 40) {
    cipLevel = 'red'
    cipDetail = `在建工程占比（${cipRatio.toFixed(1)}%）或研发资本化率（${rdCap.toFixed(1)}%）触发高危线：高度警惕延迟转固逃避折旧、利益输送或把费用藏进无形资产。`
  } else if (cipRatio >= 35 || rdCap >= 20) {
    cipLevel = 'yellow'
    cipDetail = `在建工程占比（${cipRatio.toFixed(1)}%）或研发资本化率（${rdCap.toFixed(1)}%）偏高，需结合扩产周期检查近 3 年转固率与研发摊销政策。`
  }
  items.push({
    name: '8. 在建工程异常 & 研发资本化率',
    value: `${cipRatio.toFixed(0)}% / ${rdCap.toFixed(0)}%`,
    level: cipLevel,
    detail: cipDetail
  })

  const redCount = items.filter((i) => i.level === 'red').length
  const yellowCount = items.filter((i) => i.level === 'yellow').length

  let overallLevel: FlagLevel = 'green'
  let overallTitle = '绿灯 · 八大财报排雷项基础健康'
  let overallDesc = '核心现金流、资产负债表与会计处理未见明显红线，可进入商业模式、护城河与反向估值阶段。'
  if (redCount > 0) {
    overallLevel = 'red'
    overallTitle = `红灯 · 命中 ${redCount} 项高危排雷红线`
    overallDesc = '存在显著财务质量、造假或减值隐患；除非你能用行业特殊逻辑逐条证伪，否则建议直接一票否决。'
  } else if (yellowCount > 0) {
    overallLevel = 'yellow'
    overallTitle = `黄灯 · 发现 ${yellowCount} 项需重点深挖信号`
    overallDesc = '未触发致命红线，但需结合连续 3–5 年年报附注与同行对比进一步核查异常成因。'
  }

  return { items, redCount, yellowCount, overallLevel, overallTitle, overallDesc }
})

// 6. Convertible Bond Double-Low / Call-Redemption / Downward-Revision Game
const cbPrice = ref(114.5)
const stockPrice = ref(12.6)
const convPrice = ref(13.0)
const cbRemainYears = ref(3.5)
const cbRedeemPrice = ref(112.0)
const cbCouponSum = ref(3.8)
const cbDiscountRate = ref(4.2)

const applyCbPreset = (preset: 'double_low' | 'bond_floor' | 'call_danger') => {
  if (preset === 'double_low') {
    labelName.value = '均衡双低可转债（教学样本）'
    cbPrice.value = 114.5
    stockPrice.value = 12.6
    convPrice.value = 13.0
    cbRemainYears.value = 3.5
    cbRedeemPrice.value = 112.0
    cbCouponSum.value = 3.8
    cbDiscountRate.value = 4.2
  } else if (preset === 'bond_floor') {
    labelName.value = '深度破面债性防守（教学样本）'
    cbPrice.value = 96.5
    stockPrice.value = 7.2
    convPrice.value = 12.0
    cbRemainYears.value = 2.6
    cbRedeemPrice.value = 113.0
    cbCouponSum.value = 2.8
    cbDiscountRate.value = 5.0
  } else {
    labelName.value = '高溢价强赎风险债（教学样本）'
    cbPrice.value = 148.0
    stockPrice.value = 17.5
    convPrice.value = 13.0
    cbRemainYears.value = 2.8
    cbRedeemPrice.value = 110.0
    cbCouponSum.value = 2.2
    cbDiscountRate.value = 4.0
  }
}

const cbCalc = computed(() => {
  const price = Math.max(cbPrice.value, 1)
  const sp = Math.max(stockPrice.value, 0.01)
  const cp = Math.max(convPrice.value, 0.01)
  const yrs = Math.max(cbRemainYears.value, 0.25)
  const redeem = Math.max(cbRedeemPrice.value, 100)
  const extraCoupons = Math.max(cbCouponSum.value, 0)
  const disc = Math.max(cbDiscountRate.value, 0.5) / 100

  const convValue = (100 / cp) * sp
  const premiumPct = ((price - convValue) / convValue) * 100
  const doubleLow = price + premiumPct

  // Pre-tax & After-tax (20% personal income tax on interest & redemption premium above 100)
  const preTaxTotalCash = redeem + extraCoupons
  const preTaxYtm = (Math.pow(preTaxTotalCash / price, 1 / yrs) - 1) * 100

  const interestTax = (Math.max(redeem - 100, 0) + extraCoupons) * 0.2
  const afterTaxTotalCash = preTaxTotalCash - interestTax
  const afterTaxYtm = (Math.pow(afterTaxTotalCash / price, 1 / yrs) - 1) * 100

  // Straight bond floor PV approximation
  const annualCoupon = extraCoupons / yrs
  let bondFloor = 0
  const fullYears = Math.floor(yrs)
  for (let t = 1; t <= fullYears; t++) {
    bondFloor += annualCoupon / Math.pow(1 + disc, t)
  }
  bondFloor += redeem / Math.pow(1 + disc, yrs)
  const bondFloorGapPct = ((price - bondFloor) / bondFloor) * 100

  const callTriggerStock = cp * 1.3
  const reviseTriggerStock = cp * 0.85
  const callTriggered = sp >= callTriggerStock

  let tone: FlagLevel = 'green'
  let verdict = '攻守兼备的「双低」均衡区，具备债底保护与向上弹性。'
  if (callTriggered && premiumPct > 5) {
    tone = 'red'
    verdict = `高危警告：正股已站上 130% 强赎触发线（¥${callTriggerStock.toFixed(2)}）且溢价率达 ${premiumPct.toFixed(1)}%，一旦公告强赎，溢价将瞬间归零！`
  } else if (price < 92) {
    tone = 'yellow'
    verdict = '价格已显著跌破百元面值：先按「五条违约红线」排除退市/偿债信用风险，切勿闭眼当无风险债底！'
  } else if (doubleLow > 145) {
    tone = 'yellow'
    verdict = `双低值偏高（${doubleLow.toFixed(1)}），若正股回落将承受“杀估值+杀溢价”双重回撤，追高赔率不佳。`
  } else if (doubleLow <= 125 && afterTaxYtm > 0) {
    tone = 'green'
    verdict = `典型低位高赔率区间（双低 ${doubleLow.toFixed(1)}，税后 YTM ${afterTaxYtm.toFixed(2)}%），重点核验发行人偿债能力与下修意愿。`
  }

  return {
    convValue: convValue.toFixed(2),
    premiumPct: premiumPct.toFixed(2),
    doubleLow: doubleLow.toFixed(1),
    preTaxYtm: preTaxYtm.toFixed(2),
    afterTaxYtm: afterTaxYtm.toFixed(2),
    bondFloor: bondFloor.toFixed(2),
    bondFloorGapPct: (bondFloorGapPct >= 0 ? '+' : '') + bondFloorGapPct.toFixed(1),
    callTriggerStock: callTriggerStock.toFixed(2),
    reviseTriggerStock: reviseTriggerStock.toFixed(2),
    callStatus: callTriggered ? '⚠️ 已触及 130% 强赎计数区' : `距 130% 强赎还差 +${(((callTriggerStock - sp) / sp) * 100).toFixed(1)}%`,
    tone,
    verdict
  }
})

const tabMeta: Record<TabId, { title: string; subtitle: string }> = {
  dcf: { title: '反向估值（Reverse DCF）测算报告', subtitle: '市场隐含增速与安全边际校验' },
  margin: { title: '两融强平与杠杆磨损测算报告', subtitle: '维保比例生死线与 ½σ² 波动率拖累' },
  hk: { title: '港股通税后股息 & AH 溢价测算报告', subtitle: '扣除 20%/28% 红利税后的真实性价比' },
  position: { title: '以损定仓 & 半凯利仓位测算报告', subtitle: '单笔风险预算与几何复利最优仓位' },
  redflag: { title: '年报八大财务排雷红黄绿灯体检单', subtitle: '现金流含金量 · 存贷双高 · 商誉 · 在建工程与研发资本化' },
  cb: { title: '可转债双低与强赎/下修博弈报告', subtitle: '转股溢价率 · 税后 YTM · 债底保护垫 · 130% 强赎生死线' }
}

const buildExportSummary = () => {
  const targetTitle = labelName.value.trim() ? `【${labelName.value.trim()}】` : ''
  const meta = tabMeta[activeTab.value]
  const footer = '由 Learn Economics 开源投资工具箱生成 · github.com/rodson/learn-economics'

  if (activeTab.value === 'dcf') {
    const r = reverseDcf.value
    const metrics = [
      { k: `隐含未来 ${years.value} 年 FCF 年化增速`, v: `${r.gPct}%`, tone: Number(r.gPct) >= 18 ? 'red' : 'brand' },
      { k: '当前 EV / FCF 倍数', v: `${r.currentMult}x`, tone: 'neutral' },
      { k: `第 ${years.value} 年需达到 FCF`, v: `${r.finalFcf} 亿（翻 ${r.multiple} 倍）`, tone: 'neutral' },
      { k: '现值结构（预测期 / 终值）', v: `${r.pvFlowShare}% / ${r.pvTermShare}%`, tone: 'neutral' }
    ]
    const md = [
      `### ${targetTitle}${meta.title}`,
      `- 输入参数：EV = ${ev.value} 亿 · FCF₀ = ${fcf0.value} 亿 · WACC = ${wacc.value}% · 第 ${years.value} 年退出倍数 = ${exitMult.value}x`,
      `- **市场隐含 ${years.value} 年 FCF 年化增速**：**${r.gPct}%**（第 ${years.value} 年需增至 ${r.finalFcf} 亿，翻 ${r.multiple} 倍）`,
      `- **现值占比**：前 ${years.value} 年 ${r.pvFlowShare}% / 终值 ${r.pvTermShare}%`,
      `- **商业结论**：${r.comment}`,
      '',
      `> ${footer}`
    ].join('\n')
    return { header: `${targetTitle}${meta.title}`, subtitle: meta.subtitle, verdict: r.comment, verdictTone: Number(r.gPct) >= 18 ? 'red' : 'green', metrics, md }
  }

  if (activeTab.value === 'margin') {
    const r = marginCalc.value
    const metrics = [
      { k: '总持仓 / 名义杠杆', v: `${r.total} 万（${r.leverage}x）`, tone: 'neutral' },
      { k: '初始维持担保比例', v: r.initRatio, tone: 'neutral' },
      { k: `触发 ${forceRatio.value}% 强平线所需跌幅`, v: `−${r.dropToForce}`, tone: 'red' },
      { k: '触发强平时自有本金亏损', v: `−${r.equityLossAtForce}`, tone: 'red' },
      { k: '每年刚性融资利息', v: `${r.annualInterest} 万元/年`, tone: 'neutral' },
      { k: '波动率拖累（½σ²）放大倍数', v: `${r.volDragMult} 倍`, tone: 'yellow' }
    ]
    const verdict = `下跌 ${r.dropToWarn} 触发 ${warnRatio.value}% 警戒线；跌至 −${r.dropToForce} 触发券商强平，本金已亏 −${r.equityLossAtForce}。`
    const md = [
      `### ${targetTitle}${meta.title}`,
      `- 输入参数：本金 ${equity.value} 万 · 融资 ${debt.value} 万 · 利率 ${marginRate.value}% · 警戒/强平 ${warnRatio.value}%/${forceRatio.value}%`,
      `- **名义杠杆**：${r.leverage}x（波动率拖累放大 **${r.volDragMult} 倍**）`,
      `- **强平红线**：下跌 **${r.dropToForce}** 即触及强平，届时自有本金亏损 **${r.equityLossAtForce}**`,
      `- **年度刚性利息**：${r.annualInterest} 万元`,
      '',
      `> ${footer}`
    ].join('\n')
    return { header: `${targetTitle}${meta.title}`, subtitle: meta.subtitle, verdict, verdictTone: 'red', metrics, md }
  }

  if (activeTab.value === 'hk') {
    const r = hkCalc.value
    const metrics = [
      { k: 'H 股折合人民币 / A/H 溢价', v: `¥${r.hPriceCny}（溢价 ${r.ahPremium}%）`, tone: 'neutral' },
      { k: 'A 股税后股息率（持股>1年）', v: `${r.aYield}%`, tone: 'neutral' },
      { k: '港股通税前名义股息率', v: `${r.hGrossYield}%`, tone: 'neutral' },
      { k: `港股通扣 ${hkTaxType.value}% 税后股息率`, v: `${r.hNetYield}%（差值 ${r.spread}%）`, tone: 'brand' }
    ]
    const verdict = `税后打平溢价线 ${r.breakevenPremium}%：${r.verdict}`
    const md = [
      `### ${targetTitle}${meta.title}`,
      `- 输入参数：A 股 ¥${aPrice.value} · H 股 HK$${hPriceHkd.value}（汇率 ${fxRate.value}）· 分红 ¥${dpsCny.value} · 红利税 ${hkTaxType.value}%`,
      `- **A/H 溢价率**：${r.ahPremium}%（税后打平线 ${r.breakevenPremium}%）`,
      `- **税后真实股息率**：A 股 **${r.aYield}%** vs 港股通 **${r.hNetYield}%**（差值 **${r.spread}%**）`,
      `- **结论**：${r.verdict}`,
      '',
      `> ${footer}`
    ].join('\n')
    return { header: `${targetTitle}${meta.title}`, subtitle: meta.subtitle, verdict, verdictTone: 'green', metrics, md }
  }

  if (activeTab.value === 'position') {
    const r = posCalc.value
    const metrics = [
      { k: '建议买入股数（100 股整手）', v: `${r.aShareLots} 股`, tone: 'brand' },
      { k: '建仓金额 / 占总资金比例', v: `¥${r.posAmount}（${r.posPct}%）`, tone: 'neutral' },
      { k: '触发止损实际亏损额', v: `¥${r.actualRisk}（预算 ¥${r.maxRisk}）`, tone: 'neutral' },
      { k: '满凯利 / 推荐半凯利上限', v: `${r.fullKellyPct} / ${r.halfKellyPct}`, tone: 'brand' }
    ]
    const verdict = `按单笔风险 ${riskPct.value}% 以损定仓买入 ${r.aShareLots} 股（仓位 ${r.posPct}%）；长期复利半凯利上限 ${r.halfKellyPct}。`
    const md = [
      `### ${targetTitle}${meta.title}`,
      `- 以损定仓：总资金 ¥${account.value} · 单笔风险 ${riskPct.value}% · 买入价 ¥${entryPrice.value} · 止损价 ¥${stopPrice.value}`,
      `- **建议买入**：**${r.aShareLots} 股**（金额 ¥${r.posAmount}，占总资金 **${r.posPct}%**，最大实亏 ¥${r.actualRisk}）`,
      `- **凯利参考**（胜率 ${winRate.value}% / 盈亏比 ${payOff.value}）：满凯利 ${r.fullKellyPct} · **推荐半凯利 ${r.halfKellyPct}**`,
      '',
      `> ${footer}`
    ].join('\n')
    return { header: `${targetTitle}${meta.title}`, subtitle: meta.subtitle, verdict, verdictTone: 'green', metrics, md }
  }

  if (activeTab.value === 'cb') {
    const r = cbCalc.value
    const metrics = [
      { k: '转股价值 / 转股溢价率', v: `¥${r.convValue}（${r.premiumPct}%）`, tone: Number(r.premiumPct) > 40 ? 'yellow' : 'neutral' },
      { k: '双低值（现价 + 溢价率×100）', v: r.doubleLow, tone: Number(r.doubleLow) <= 130 ? 'brand' : 'yellow' },
      { k: '税前 / 税后到期收益率 YTM', v: `${r.preTaxYtm}% / ${r.afterTaxYtm}%`, tone: Number(r.afterTaxYtm) > 0 ? 'brand' : 'neutral' },
      { k: '纯债债底价值 / 偏离债底', v: `¥${r.bondFloor}（${r.bondFloorGapPct}%）`, tone: 'neutral' },
      { k: '130% 强赎正股触发线', v: `¥${r.callTriggerStock}`, tone: r.tone === 'red' ? 'red' : 'neutral' },
      { k: '85% 下修博弈正股线', v: `¥${r.reviseTriggerStock}`, tone: 'neutral' }
    ]
    const md = [
      `### ${targetTitle}${meta.title}`,
      `- 输入参数：转债现价 ¥${cbPrice.value} · 正股 ¥${stockPrice.value} · 转股价 ¥${convPrice.value} · 剩余 ${cbRemainYears.value} 年 · 到期赎回价 ¥${cbRedeemPrice.value}`,
      `- **双低指标**：转股价值 ¥${r.convValue} · 溢价率 **${r.premiumPct}%** · **双低值 ${r.doubleLow}**`,
      `- **债底与收益**：纯债价值 ¥${r.bondFloor}（溢价 ${r.bondFloorGapPct}%） · 税前/税后 YTM **${r.preTaxYtm}% / ${r.afterTaxYtm}%**`,
      `- **条款博弈**：130% 强赎线 ¥${r.callTriggerStock}（${r.callStatus}） · 85% 下修线 ¥${r.reviseTriggerStock}`,
      `- **结论**：${r.verdict}`,
      '',
      `> ${footer}`
    ].join('\n')
    return { header: `${targetTitle}${meta.title}`, subtitle: meta.subtitle, verdict: r.verdict, verdictTone: r.tone, metrics, md }
  }

  // redflag
  const r = redFlagResult.value
  const emojiMap: Record<FlagLevel, string> = { green: '🟢', yellow: '🟡', red: '🔴' }
  const metrics = r.items.map((item) => ({
    k: item.name,
    v: item.value,
    tone: item.level
  }))
  const md = [
    `### ${targetTitle}${meta.title}`,
    `**综合体检结论**：${r.overallTitle} — ${r.overallDesc}`,
    '',
    '| 排雷项目 | 读数 | 状态 | 诊断 |',
    '| :--- | :---: | :---: | :--- |',
    ...r.items.map((i) => `| ${i.name} | \`${i.value}\` | ${emojiMap[i.level]} | ${i.detail} |`),
    '',
    `> ${footer}`
  ].join('\n')
  return {
    header: `${targetTitle}${meta.title}`,
    subtitle: meta.subtitle,
    verdict: `${r.overallTitle}：${r.overallDesc}`,
    verdictTone: r.overallLevel,
    metrics,
    md
  }
}

const copyMarkdown = async () => {
  const { md } = buildExportSummary()
  try {
    if (typeof navigator !== 'undefined' && navigator.clipboard) {
      await navigator.clipboard.writeText(md)
    } else {
      const ta = document.createElement('textarea')
      ta.value = md
      document.body.appendChild(ta)
      ta.select()
      document.execCommand('copy')
      document.body.removeChild(ta)
    }
    copyFeedback.value = '✅ 已复制 Markdown 结论'
  } catch {
    copyFeedback.value = '⚠️ 复制失败，请检查浏览器权限'
  }
  setTimeout(() => {
    copyFeedback.value = ''
  }, 2400)
}

const wrapTextLines = (ctx: CanvasRenderingContext2D, text: string, maxWidth: number): string[] => {
  const lines: string[] = []
  let current = ''
  for (const ch of text) {
    const next = current + ch
    if (ctx.measureText(next).width > maxWidth && current) {
      lines.push(current)
      current = ch
    } else {
      current = next
    }
  }
  if (current) lines.push(current)
  return lines
}

const drawRoundedRect = (
  ctx: CanvasRenderingContext2D,
  x: number,
  y: number,
  w: number,
  h: number,
  r: number
) => {
  ctx.beginPath()
  ctx.moveTo(x + r, y)
  ctx.arcTo(x + w, y, x + w, y + h, r)
  ctx.arcTo(x + w, y + h, x, y + h, r)
  ctx.arcTo(x, y + h, x, y, r)
  ctx.arcTo(x, y, x + w, y, r)
  ctx.closePath()
}

const exportCardPng = () => {
  if (typeof document === 'undefined') return
  const summary = buildExportSummary()
  const W = 1080
  const cols = 2
  const rows = Math.ceil(summary.metrics.length / cols)
  const cardH = 92
  const gap = 16
  const gridTop = 250
  const gridHeight = rows * cardH + (rows - 1) * gap
  const H = Math.max(620, gridTop + gridHeight + 110)

  const canvas = document.createElement('canvas')
  const dpr = 2
  canvas.width = W * dpr
  canvas.height = H * dpr
  const ctx = canvas.getContext('2d')
  if (!ctx) return
  ctx.scale(dpr, dpr)

  const fontStack = '-apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", "Segoe UI", sans-serif'

  // Background gradient
  const grad = ctx.createLinearGradient(0, 0, W, H)
  grad.addColorStop(0, '#0b1120')
  grad.addColorStop(1, '#0f172a')
  ctx.fillStyle = grad
  ctx.fillRect(0, 0, W, H)

  // Subtle border
  drawRoundedRect(ctx, 20, 20, W - 40, H - 40, 20)
  ctx.strokeStyle = '#1e293b'
  ctx.lineWidth = 2
  ctx.stroke()

  // Brand pill
  drawRoundedRect(ctx, 52, 48, 250, 32, 16)
  ctx.fillStyle = 'rgba(16, 185, 129, 0.16)'
  ctx.fill()
  ctx.strokeStyle = 'rgba(52, 211, 153, 0.45)'
  ctx.lineWidth = 1
  ctx.stroke()
  ctx.fillStyle = '#34d399'
  ctx.font = `600 14px ${fontStack}`
  ctx.fillText('LEARN ECONOMICS · 开源投研工具', 68, 69)

  // Date stamp
  const today = new Date().toISOString().slice(0, 10)
  ctx.fillStyle = '#64748b'
  ctx.font = `500 14px ${fontStack}`
  ctx.textAlign = 'right'
  ctx.fillText(`生成日期：${today}`, W - 52, 69)
  ctx.textAlign = 'left'

  // Title & subtitle
  ctx.fillStyle = '#f8fafc'
  ctx.font = `700 30px ${fontStack}`
  ctx.fillText(summary.header.slice(0, 34), 52, 124)

  ctx.fillStyle = '#94a3b8'
  ctx.font = `400 16px ${fontStack}`
  ctx.fillText(summary.subtitle, 52, 154)

  // Verdict banner
  const toneColors: Record<string, { bg: string; border: string; fg: string }> = {
    green: { bg: 'rgba(16, 185, 129, 0.14)', border: '#10b981', fg: '#34d399' },
    brand: { bg: 'rgba(16, 185, 129, 0.14)', border: '#10b981', fg: '#34d399' },
    yellow: { bg: 'rgba(245, 158, 11, 0.14)', border: '#f59e0b', fg: '#fbbf24' },
    red: { bg: 'rgba(239, 68, 68, 0.14)', border: '#ef4444', fg: '#f87171' },
    neutral: { bg: '#111827', border: '#334155', fg: '#f8fafc' }
  }
  const vt = toneColors[summary.verdictTone] || toneColors.green
  drawRoundedRect(ctx, 52, 174, W - 104, 58, 12)
  ctx.fillStyle = vt.bg
  ctx.fill()
  ctx.strokeStyle = vt.border
  ctx.lineWidth = 1.5
  ctx.stroke()

  ctx.fillStyle = vt.fg
  ctx.font = `600 16px ${fontStack}`
  const verdictLines = wrapTextLines(ctx, summary.verdict, W - 140).slice(0, 2)
  verdictLines.forEach((line, i) => {
    ctx.fillText(line, 70, 200 + i * 22)
  })

  // Metric cards
  const cardW = (W - 104 - gap) / 2
  summary.metrics.forEach((m, idx) => {
    const col = idx % cols
    const row = Math.floor(idx / cols)
    const x = 52 + col * (cardW + gap)
    const y = gridTop + row * (cardH + gap)
    const t = toneColors[m.tone] || toneColors.neutral

    drawRoundedRect(ctx, x, y, cardW, cardH, 12)
    ctx.fillStyle = '#111827'
    ctx.fill()
    ctx.strokeStyle = '#1f2937'
    ctx.lineWidth = 1.2
    ctx.stroke()

    // Left accent bar
    drawRoundedRect(ctx, x, y, 5, cardH, 3)
    ctx.fillStyle = t.border
    ctx.fill()

    ctx.fillStyle = '#94a3b8'
    ctx.font = `500 14px ${fontStack}`
    ctx.fillText(m.k, x + 20, y + 32)

    ctx.fillStyle = t.fg
    ctx.font = `700 24px ${fontStack}`
    ctx.fillText(m.v, x + 20, y + 70)
  })

  // Footer
  const footerY = H - 48
  ctx.strokeStyle = '#1e293b'
  ctx.beginPath()
  ctx.moveTo(52, footerY - 26)
  ctx.lineTo(W - 52, footerY - 26)
  ctx.stroke()

  ctx.fillStyle = '#94a3b8'
  ctx.font = `600 14px ${fontStack}`
  ctx.fillText('github.com/rodson/learn-economics · 不喊单 · 第一性原理开源投资手册', 52, footerY)

  ctx.fillStyle = '#64748b'
  ctx.font = `400 13px ${fontStack}`
  ctx.textAlign = 'right'
  ctx.fillText('仅作学习测算参考，不构成投资建议', W - 52, footerY)

  const link = document.createElement('a')
  link.download = `learn-economics-${activeTab.value}-${today}.png`
  link.href = canvas.toDataURL('image/png')
  link.click()

  exportFeedback.value = '🖼️ 已导出 PNG 体检卡片'
  setTimeout(() => {
    exportFeedback.value = ''
  }, 2400)
}
</script>

<template>
  <div class="calc-wrap" :class="{ 'single-mode': props.singleMode }">
    <div v-if="props.singleMode" class="single-header">
      <div>
        <div class="single-badge">交互算一算 · 随读随测</div>
        <div class="single-title">{{ props.title || tabMeta[activeTab].title }}</div>
      </div>
      <a class="single-all-link" href="/learn-economics/tools/投资计算器">打开完整六合一工具箱 →</a>
    </div>

    <div v-else class="calc-tabs">
      <button :class="{ active: activeTab === 'dcf' }" @click="activeTab = 'dcf'">1. 反向估值 (Reverse DCF)</button>
      <button :class="{ active: activeTab === 'margin' }" @click="activeTab = 'margin'">2. 两融强平与杠杆磨损</button>
      <button :class="{ active: activeTab === 'hk' }" @click="activeTab = 'hk'">3. 港股通税后股息 & AH 溢价</button>
      <button :class="{ active: activeTab === 'position' }" @click="activeTab = 'position'">4. 以损定仓 & 半凯利</button>
      <button :class="{ active: activeTab === 'redflag' }" @click="activeTab = 'redflag'">5. 年报八大财务排雷体检器</button>
      <button :class="{ active: activeTab === 'cb' }" @click="activeTab = 'cb'">6. 可转债双低与强赎博弈</button>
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

    <!-- Tab 5: 8-Point Financial Red-Flag Screener -->
    <div v-if="activeTab === 'redflag'" class="calc-panel">
      <div class="preset-bar">
        <span>一键载入教学/历史样本：</span>
        <button type="button" @click="applyRedFlagPreset('healthy')">✅ 健康制造白马</button>
        <button type="button" @click="applyRedFlagPreset('cash_debt_trap')">🚨 康美式存贷双高样本</button>
        <button type="button" @click="applyRedFlagPreset('goodwill_bloat')">⚠️ 高商誉+研发虚胖样本</button>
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
        <label>在建工程（亿元）<input v-model.number="cip" type="number" step="1" min="0" /></label>
        <label>固定资产（亿元）<input v-model.number="fixedAssets" type="number" step="2" min="0" /></label>
        <label>研发支出资本化率（%）<input v-model.number="rdCapRatio" type="number" step="2" min="0" max="100" /></label>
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

    <!-- Tab 6: Convertible Bond Double-Low & Redemption Game -->
    <div v-if="activeTab === 'cb'" class="calc-panel">
      <div class="preset-bar">
        <span>一键载入典型转债形态：</span>
        <button type="button" @click="applyCbPreset('double_low')">⚖️ 均衡双低债</button>
        <button type="button" @click="applyCbPreset('bond_floor')">🛡️ 破面债性防守</button>
        <button type="button" @click="applyCbPreset('call_danger')">🚨 高溢价强赎危险区</button>
      </div>
      <div class="calc-grid">
        <label>转债现价（元/张）<input v-model.number="cbPrice" type="number" step="0.5" min="30" max="500" /></label>
        <label>正股现价（元）<input v-model.number="stockPrice" type="number" step="0.2" min="0.5" /></label>
        <label>当前转股价（元）<input v-model.number="convPrice" type="number" step="0.2" min="0.5" /></label>
        <label>剩余年限（年）<input v-model.number="cbRemainYears" type="number" step="0.2" min="0.3" max="6" /></label>
        <label>到期赎回价（含最后年息）<input v-model.number="cbRedeemPrice" type="number" step="0.5" min="100" max="130" /></label>
        <label>剩余期间其余票息合计（元）<input v-model.number="cbCouponSum" type="number" step="0.2" min="0" max="20" /></label>
        <label>同评级纯债贴现率（%）<input v-model.number="cbDiscountRate" type="number" step="0.2" min="1.5" max="15" /></label>
      </div>
      <div class="verdict-banner" :class="cbCalc.tone">
        <strong>{{ cbCalc.callStatus }} · 双低值 {{ cbCalc.doubleLow }}</strong>
        <span>{{ cbCalc.verdict }}</span>
      </div>
      <div class="calc-results">
        <div class="metric">
          <span>转股价值 / 转股溢价率</span>
          <strong>¥{{ cbCalc.convValue }}（{{ cbCalc.premiumPct }}%）</strong>
        </div>
        <div class="metric highlight">
          <span>双低值（现价 + 溢价率×100）</span>
          <strong>{{ cbCalc.doubleLow }}</strong>
        </div>
        <div class="metric">
          <span>税前 / 扣20%税后 YTM</span>
          <strong>{{ cbCalc.preTaxYtm }}% / {{ cbCalc.afterTaxYtm }}%</strong>
        </div>
        <div class="metric">
          <span>纯债债底价值 / 偏离债底</span>
          <strong>¥{{ cbCalc.bondFloor }}（{{ cbCalc.bondFloorGapPct }}%）</strong>
        </div>
        <div class="metric" :class="{ danger: cbCalc.tone === 'red' }">
          <span>130% 强赎正股触发线</span>
          <strong>¥{{ cbCalc.callTriggerStock }}</strong>
        </div>
        <div class="metric">
          <span>85% 下修博弈正股线</span>
          <strong>¥{{ cbCalc.reviseTriggerStock }}</strong>
        </div>
      </div>
    </div>

    <!-- Export & Share Toolbar -->
    <div class="export-bar">
      <input
        v-model="labelName"
        type="text"
        class="label-input"
        placeholder="可选：输入标的名称（如 600519 贵州茅台）印在导出卡片上"
      />
      <div class="export-actions">
        <button type="button" class="export-btn" @click="copyMarkdown">
          {{ copyFeedback || '📋 复制 Markdown 结论' }}
        </button>
        <button type="button" class="export-btn primary" @click="exportCardPng">
          {{ exportFeedback || '🖼️ 导出体检卡片 PNG' }}
        </button>
      </div>
    </div>

    <div class="calc-footer-cta">
      <span>觉得顺手？欢迎去 GitHub 点个 ⭐ 收藏，或在 Discussions 晒出你的体检卡片</span>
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
.single-header {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  margin-bottom: 16px;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--vp-c-divider);
}
.single-badge {
  display: inline-block;
  font-size: 0.74rem;
  font-weight: 600;
  color: var(--vp-c-brand-1);
  background: var(--vp-c-brand-soft);
  padding: 2px 8px;
  border-radius: 999px;
  margin-bottom: 4px;
}
.single-title {
  font-size: 1.02rem;
  font-weight: 700;
  color: var(--vp-c-text-1);
}
.single-all-link {
  font-size: 0.84rem;
  font-weight: 600;
  color: var(--vp-c-brand-1);
  text-decoration: none;
}
.single-all-link:hover {
  text-decoration: underline;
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
  background: #059669;
  border-color: #059669;
  color: #ffffff;
  font-weight: 600;
}
:global(.dark) .calc-tabs button.active {
  background: #059669;
  border-color: #10b981;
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
  grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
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
.calc-grid input:focus,
.calc-grid select:focus,
.label-input:focus {
  outline: none;
  border-color: var(--vp-c-brand-1);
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
:global(.dark) .metric.danger strong {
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
:global(.dark) .verdict-banner.green strong {
  color: #34d399;
}
.verdict-banner.yellow {
  border-color: #f59e0b;
  background: rgba(245, 158, 11, 0.12);
}
.verdict-banner.yellow strong {
  color: #d97706;
}
:global(.dark) .verdict-banner.yellow strong {
  color: #fbbf24;
}
.verdict-banner.red {
  border-color: #ef4444;
  background: rgba(239, 68, 68, 0.1);
}
.verdict-banner.red strong {
  color: #dc2626;
}
:global(.dark) .verdict-banner.red strong {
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
.export-bar {
  margin-top: 16px;
  padding-top: 14px;
  border-top: 1px dashed var(--vp-c-divider);
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}
.label-input {
  flex: 1 1 240px;
  padding: 7px 11px;
  border-radius: 8px;
  border: 1px solid var(--vp-c-divider);
  background: var(--vp-c-bg);
  color: var(--vp-c-text-1);
  font-size: 0.84rem;
}
.export-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}
.export-btn {
  padding: 7px 12px;
  border-radius: 8px;
  border: 1px solid var(--vp-c-divider);
  background: var(--vp-c-bg);
  color: var(--vp-c-text-1);
  font-size: 0.83rem;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.15s ease;
}
.export-btn:hover {
  border-color: var(--vp-c-brand-1);
  color: var(--vp-c-brand-1);
}
.export-btn.primary {
  background: #059669;
  border-color: #059669;
  color: #ffffff;
}
.export-btn.primary:hover {
  background: #047857;
  border-color: #047857;
  color: #ffffff;
}
.calc-footer-cta {
  margin-top: 14px;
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
  background: #059669;
  border-color: #059669;
  color: #ffffff;
}
</style>
