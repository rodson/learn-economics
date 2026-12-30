---
layout: home
markdownStyles: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="cover">
  <p class="cover-eyebrow">Learn Economics · 中文金融投资文档</p>
  <h1 class="cover-title">金融投资知识体系</h1>
  <p class="cover-lead">从股票与基金入门、公司与基本面、宏观周期与大类资产，到 A/H 实战、技术面、组合管理与行为金融。</p>
  <div class="cover-actions">
    <a class="cover-primary" :href="withBase('/curriculum/股票与股权的本质')">开始阅读 <span aria-hidden="true">→</span></a>
    <a class="cover-secondary" :href="withBase('/学习路线')">阅读顺序</a>
  </div>
</div>

<div class="home-index">
  <p class="home-index-label">目录</p>
  <div class="index-list">
    <a class="index-row" :href="withBase('/curriculum/股票与股权的本质')">
      <span class="index-num">01</span>
      <span class="index-body"><strong>投资入门</strong><em>股票 · 基金 · 债券 · 定投 · 年报速读 · 估值</em></span>
      <span class="index-arrow" aria-hidden="true">→</span>
    </a>
    <a class="index-row" :href="withBase('/股票涨跌的底层原理')">
      <span class="index-num">02</span>
      <span class="index-body"><strong>公司与基本面</strong><em>定价机制 · 商业模式 · 财务排雷 · 安全边际 · 案例复盘</em></span>
      <span class="index-arrow" aria-hidden="true">→</span>
    </a>
    <a class="index-row" :href="withBase('/美联储利率政策与美债收益率')">
      <span class="index-num">03</span>
      <span class="index-body"><strong>宏观与周期</strong><em>中美利率 · 信用周期 · 通胀 · 汇率 · 大类资产</em></span>
      <span class="index-arrow" aria-hidden="true">→</span>
    </a>
    <a class="index-row" :href="withBase('/A股市场生态、资金结构与风格轮动框架')">
      <span class="index-num">04</span>
      <span class="index-body"><strong>A/H 市场实战</strong><em>资金生态 · 差异化打法 · 港股通 · 可转债</em></span>
      <span class="index-arrow" aria-hidden="true">→</span>
    </a>
    <a class="index-row" :href="withBase('/卖出艺术、持仓跟踪与动态换股框架')">
      <span class="index-num">05</span>
      <span class="index-body"><strong>组合与交易纪律</strong><em>卖出 · 杠杆底线 · 组合构建 · 行为金融</em></span>
      <span class="index-arrow" aria-hidden="true">→</span>
    </a>
  </div>
</div>

<div class="home-refs">
  <a :href="withBase('/资产定价总纲')">三面定价链</a>
  <a :href="withBase('/口径与阈值对照表')">数值口径</a>
  <a :href="withBase('/cases/康美药业与康得新财务排雷复盘')">案例复盘</a>
  <a :href="withBase('/完整投资决策全链条算例')">全链条算例</a>
  <a :href="withBase('/学习路线')">阅读顺序</a>
  <a :href="withBase('/术语表')">术语表</a>
  <a :href="withBase('/新手FAQ')">常见问题</a>
  <a :href="withBase('/templates/个人投资宪章IPS模板')">投资宪章模板</a>
  <a :href="withBase('/templates/股票核心假设监控卡片')">假设监控卡片</a>
</div>
