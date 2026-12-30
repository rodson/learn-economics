---
layout: home
markdownStyles: false
---

<script setup>
import { ref } from 'vue'
import { withBase } from 'vitepress'

const active = ref(0)

const chapters = [
  {
    num: '01',
    title: '投资入门',
    desc: '股票 · 基金 · 债券 · 定投 · 年报速读 · 估值',
    count: '8 篇',
    note: '先认识资产本身：买股票买到了什么、基金净值怎么算、债券为什么会被利率打动，再用六步流程走完第一次「买或不买」的决策。',
    start: '股票与股权的本质',
    link: '/curriculum/股票与股权的本质'
  },
  {
    num: '02',
    title: '公司与基本面',
    desc: '定价机制 · 商业模式 · 财务排雷 · 安全边际',
    count: '7 篇',
    note: '从订单簿与预期差解释涨跌，再用三张表勾稽、ROIC 与反向估值，判断一门生意值不值得买、当前价格隐含了多乐观的假设。',
    start: '股票涨跌的底层原理',
    link: '/股票涨跌的底层原理'
  },
  {
    num: '03',
    title: '宏观与周期',
    desc: '中美利率 · 信用周期 · 通胀 · 汇率 · 大类资产',
    count: '18 篇',
    note: '全书主线。政策利率与央行资产负债表如何变成折现率，再经信用、通胀、就业、汇率传导到债券、ETF、商品与黄金。',
    start: '美联储利率政策与美债收益率',
    link: '/美联储利率政策与美债收益率'
  },
  {
    num: '04',
    title: 'A/H 市场实战',
    desc: '资金生态 · 差异化打法 · 港股通 · 可转债',
    count: '6 篇',
    note: '把第一性原理落到本土规则上：涨跌停与 T+1、红利税与汇率点差、转债条款与基差，以及二十年牛熊里的资金结构。',
    start: 'A股市场生态、资金结构与风格轮动框架',
    link: '/A股市场生态、资金结构与风格轮动框架'
  },
  {
    num: '05',
    title: '组合与交易纪律',
    desc: '卖出 · 杠杆底线 · 组合构建 · 行为金融',
    count: '14 篇',
    note: '把前面的判断装进能长期执行的账户规则：以损定仓、再平衡、几何复利、收益归因，以及技术面作为执行层的证据边界。',
    start: '卖出艺术、持仓跟踪与动态换股框架',
    link: '/卖出艺术、持仓跟踪与动态换股框架'
  }
]

const starts = [
  { label: '第一课 · 10 分钟', title: '买股票，到底买到了什么', link: '/curriculum/股票与股权的本质' },
  { label: '骨架 · 一条链', title: '宏观、基本面、技术面在哪一层', link: '/资产定价总纲' },
  { label: '实操 · 全链条', title: '独立完成一次投资决策', link: '/完整投资决策全链条算例' },
  { label: '复盘 · 6 个案例', title: '把方法放到真实财报上', link: '/cases/康美药业与康得新财务排雷复盘' }
]
</script>

<div class="cover">
<div class="cover-grid">
<div class="cover-main">
<p class="cover-eyebrow">Learn Economics · 中文金融投资文档</p>
<h1 class="cover-title">金融投资知识体系</h1>
<p class="cover-lead">以宏观周期、央行政策与全球流动性为主线，把通胀、就业、美债、信用与汇率串成一条定价链；再落到资产配置、基本面估值、技术面与组合纪律，直到你能独立完成一次投资决策。</p>
<ul class="cover-meta">
<li>67 篇文章</li>
<li>7 个主题</li>
<li>45 张图解</li>
<li>6 篇真实案例</li>
</ul>
<div class="cover-actions">
<a class="cover-primary" :href="withBase('/curriculum/股票与股权的本质')">开始阅读 <span aria-hidden="true">→</span></a>
<a class="cover-secondary" :href="withBase('/学习路线')">阅读顺序 <span aria-hidden="true">→</span></a>
</div>
<p class="cover-repo">开源于 <a href="https://github.com/rodson/learn-economics">GitHub</a> · 觉得有用给个 <a href="https://github.com/rodson/learn-economics/stargazers">⭐ Star</a>，或 <a href="https://github.com/rodson/learn-economics/blob/main/CONTRIBUTING.md">帮忙纠错</a></p>
</div>
<aside class="chain-panel" aria-label="三面定价链示意">
<p class="chain-eyebrow">一条定价链</p>
<ol class="chain-steps">
<li><span class="chain-step-name">宏观输入</span><span class="chain-value">r_f · ERP · 期限溢价</span></li>
<li><span class="chain-step-name">分母与分子</span><span class="chain-value">r_e = r_f + ERP</span></li>
<li><span class="chain-step-name">定价</span><span class="chain-value">P = EPS × PE</span></li>
<li><span class="chain-step-name">执行层</span><span class="chain-value">预期差 · 量价 · 摩擦</span></li>
<li><span class="chain-step-name">组合层</span><span class="chain-value">G ≈ μ − ½σ²</span></li>
</ol>
<p class="chain-foot"><a :href="withBase('/资产定价总纲')">看完整推导 →</a></p>
</aside>
</div>
</div>

<div class="home-index">
  <p class="home-index-label">五个主题阶段</p>
  <div class="chapter-layout">
    <div class="chapter-list">
      <a
        v-for="(c, i) in chapters"
        :key="c.num"
        class="chapter-row"
        :class="{ active: active === i }"
        :href="withBase(c.link)"
        @mouseenter="active = i"
        @focus="active = i"
        @click="active = i"
      >
        <span class="chapter-num">{{ c.num }}</span>
        <span class="chapter-body"><strong>{{ c.title }}</strong><em>{{ c.desc }}</em></span>
        <span class="chapter-count">{{ c.count }}</span>
        <span class="chapter-arrow" aria-hidden="true">→</span>
      </a>
    </div>
    <aside class="chapter-preview">
      <Transition name="chapter" mode="out-in">
        <div :key="active" class="chapter-preview-inner">
          <span class="chapter-preview-num">{{ chapters[active].num }} <span aria-hidden="true">/ 05</span></span>
          <h3>{{ chapters[active].title }}</h3>
          <p>{{ chapters[active].note }}</p>
          <a class="chapter-preview-link" :href="withBase(chapters[active].link)">
            起点 · {{ chapters[active].start }} <span aria-hidden="true">→</span>
          </a>
        </div>
      </Transition>
    </aside>
  </div>
</div>

<div class="home-start">
  <p class="home-index-label">从这里开始</p>
  <div class="start-grid">
    <a v-for="s in starts" :key="s.title" class="start-card" :href="withBase(s.link)">
      <span class="start-label">{{ s.label }}</span>
      <strong>{{ s.title }}</strong>
      <span class="start-arrow" aria-hidden="true">→</span>
    </a>
  </div>
</div>

<div class="home-refs">
  <span class="home-refs-label">索引与模板</span>
  <a href="https://github.com/rodson/learn-economics">GitHub 仓库 · ⭐ Star</a>
  <a :href="withBase('/资产定价总纲')">三面定价链</a>
  <a :href="withBase('/口径与阈值对照表')">数值口径</a>
  <a :href="withBase('/完整投资决策全链条算例')">全链条算例</a>
  <a :href="withBase('/学习路线')">阅读顺序</a>
  <a :href="withBase('/术语表')">术语表</a>
  <a :href="withBase('/新手FAQ')">常见问题</a>
  <a :href="withBase('/templates/个人投资宪章IPS模板')">投资宪章模板</a>
  <a :href="withBase('/templates/股票核心假设监控卡片')">假设监控卡片</a>
</div>
