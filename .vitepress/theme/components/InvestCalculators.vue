<script setup lang="ts">
import { computed, ref } from 'vue'

const activeTab = ref<'dcf' | 'margin' | 'hk' | 'position'>('dcf')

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
</script>

<template>
  <div class="calc-wrap">
    <div class="calc-tabs">
      <button :class="{ active: activeTab === 'dcf' }" @click="activeTab = 'dcf'">1. 反向估值 (Reverse DCF)</button>
      <button :class="{ active: activeTab === 'margin' }" @click="activeTab = 'margin'">2. 两融强平与杠杆磨损</button>
      <button :class="{ active: activeTab === 'hk' }" @click="activeTab = 'hk'">3. 港股通税后股息 & AH 溢价</button>
      <button :class="{ active: activeTab === 'position' }" @click="activeTab = 'position'">4. 以损定仓 & 半凯利</button>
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
.calc-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 12px;
  margin-bottom: 16px;
}
.calc-grid label {
  display: flex;
  flex-direction: column;
  gap: 6px;
  font-size: 0.85rem;
  color: var(--vp-c-text-2);
}
.calc-grid input,
.calc-grid select {
  padding: 8px 10px;
  border-radius: 8px;
  border: 1px solid var(--vp-c-divider);
  background: var(--vp-c-bg);
  color: var(--vp-c-text-1);
  font-size: 0.95rem;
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
</style>
