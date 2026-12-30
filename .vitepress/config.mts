import { defineConfig } from 'vitepress'

const base = '/learn-economics/'

export default defineConfig({
  srcDir: 'docs',
  base,
  lang: 'zh-CN',
  title: 'Learn Economics',
  description: '金融投资文档：覆盖从股票与基金入门、公司与基本面、宏观周期与大类资产，到 A/H 实战、技术面、组合管理与行为金融。',
  lastUpdated: true,
  cleanUrls: true,
  sitemap: {
    hostname: 'https://rodson.github.io/learn-economics/'
  },
  markdown: {
    math: true
  },
  ignoreDeadLinks: false,
  head: [
    ['link', { rel: 'icon', type: 'image/svg+xml', href: `${base}favicon.svg` }],
    ['meta', { name: 'theme-color', content: '#1d5c57' }],
    ['meta', { property: 'og:type', content: 'website' }],
    ['meta', { property: 'og:site_name', content: 'Learn Economics' }],
    ['meta', { property: 'og:locale', content: 'zh_CN' }],
    ['meta', { property: 'og:url', content: 'https://rodson.github.io/learn-economics/' }],
    ['meta', { property: 'og:title', content: 'Learn Economics' }],
    [
      'meta',
      {
        property: 'og:description',
        content: '金融投资文档：覆盖从股票与基金入门、公司与基本面、宏观周期与大类资产，到 A/H 实战、技术面、组合管理与行为金融。'
      }
    ],
    ['meta', { property: 'og:image', content: 'https://rodson.github.io/learn-economics/social-preview.png' }],
    ['meta', { name: 'twitter:card', content: 'summary_large_image' }],
    ['meta', { name: 'twitter:image', content: 'https://rodson.github.io/learn-economics/social-preview.png' }]
  ],
  themeConfig: {
    siteTitle: 'Learn Economics',
    socialLinks: [
      {
        icon: {
          svg: '<svg viewBox="0 0 24 24" width="24" height="24" fill="currentColor" aria-hidden="true"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12" /></svg>'
        },
        link: 'https://github.com/rodson/learn-economics',
        ariaLabel: 'GitHub 仓库：learn-economics'
      }
    ],
    nav: [
      { text: '首页', link: '/' },
      { text: '阅读顺序', link: '/学习路线' },
      { text: '定价总纲', link: '/资产定价总纲' },
      { text: '案例复盘', link: '/cases/康美药业与康得新财务排雷复盘' },
      { text: '术语表', link: '/术语表' },
      { text: '常见问题', link: '/新手FAQ' }
    ],
    search: {
      provider: 'local',
      options: {
        translations: {
          button: {
            buttonText: '搜索',
            buttonAriaLabel: '搜索'
          },
          modal: {
            noResultsText: '未找到相关内容',
            resetButtonTitle: '清除搜索条件',
            footer: {
              selectText: '选择',
              navigateText: '切换',
              closeText: '关闭'
            }
          }
        }
      }
    },
    outline: {
      level: [2, 3],
      label: '目录'
    },
    docFooter: {
      prev: '上一页',
      next: '下一页'
    },
    lastUpdated: {
      text: '更新于'
    },
    returnToTopLabel: '返回顶部',
    sidebarMenuLabel: '目录导航',
    darkModeSwitchLabel: '外观主题',
    editLink: {
      pattern: 'https://github.com/rodson/learn-economics/edit/main/docs/:path',
      text: '在 GitHub 上纠错'
    },
    footer: {
      message: 'CC BY-NC-SA 4.0 · 内容仅供学习研究，不构成投资建议 · <a href="https://github.com/rodson/learn-economics">GitHub 仓库</a> · <a href="https://github.com/rodson/learn-economics/stargazers">⭐ Star</a> · <a href="https://github.com/rodson/learn-economics/blob/main/CONTRIBUTING.md">参与纠错</a>',
      copyright: 'Learn Economics'
    },
    sidebar: [
      {
        text: '一、投资入门',
        collapsed: false,
        items: [
          { text: '股票与股权的本质', link: '/curriculum/股票与股权的本质' },
          { text: '基金与指数入门', link: '/curriculum/基金与指数入门' },
          { text: '债券与固收入门', link: '/curriculum/债券与固收入门' },
          { text: '定投与再平衡', link: '/curriculum/定投与再平衡' },
          { text: '年报速读入门', link: '/curriculum/年报速读入门' },
          { text: '估值入门与低PE陷阱', link: '/curriculum/估值入门与低PE陷阱' },
          { text: '第一份完整投资决策', link: '/curriculum/第一份完整投资决策' },
          { text: '账户、交易成本与防骗', link: '/账户、交易成本与防骗' }
        ]
      },
      {
        text: '二、公司与基本面',
        collapsed: false,
        items: [
          { text: '股票涨跌的底层原理', link: '/股票涨跌的底层原理' },
          { text: '基本面选股与商业分析框架', link: '/基本面选股与商业分析框架' },
          { text: '年报快速阅读与财务排雷指南', link: '/年报快速阅读与财务排雷指南' },
          { text: '财务报表勾稽与营运资本', link: '/财务报表勾稽与营运资本' },
          { text: '股票估值方法与安全边际', link: '/股票估值方法与安全边际' },
          { text: '中观行业研究与产能周期投资框架', link: '/中观行业研究与产能周期投资框架' },
          { text: '企业护城河评估与动态跟踪', link: '/企业护城河评估与动态跟踪' }
        ]
      },
      {
        text: '三、宏观、周期与大类资产',
        collapsed: true,
        items: [
          { text: '美联储利率政策与美债收益率', link: '/美联储利率政策与美债收益率' },
          { text: '中国宏观经济、信用周期与流动性框架', link: '/中国宏观经济、信用周期与流动性框架' },
          { text: '宏观周期与指标口径', link: '/宏观周期与指标口径' },
          { text: '康波周期理论', link: '/康波周期理论' },
          { text: 'CPI与PPI通胀传导与资产定价', link: '/CPI与PPI通胀传导与资产定价' },
          { text: '非农就业数据（NFP）深度解析', link: '/非农就业数据（NFP）深度解析' },
          { text: '财政政策、主权债务与财政主导机制', link: '/财政政策、主权债务与财政主导机制' },
          { text: '美联储如何根据CPI、PPI与非农决策', link: '/美联储如何根据CPI、PPI与非农决策' },
          { text: '美联储资产负债表与流动性机制', link: '/美联储资产负债表与流动性机制' },
          { text: '离岸美元、互换线与跨境美元信用', link: '/离岸美元、互换线与跨境美元信用' },
          { text: 'BOJ与ECB政策框架及非美央行反应函数', link: '/BOJ与ECB政策框架及非美央行反应函数' },
          { text: '信用周期、信用利差与金融危机传导机制', link: '/信用周期、信用利差与金融危机传导机制' },
          { text: '汇率定价、美元潮汐与全球套息交易', link: '/汇率定价、美元潮汐与全球套息交易' },
          { text: '债券投资与固收配置实操指南', link: '/债券投资与固收配置实操指南' },
          { text: '宽基指数与ETF实操选型指南', link: '/宽基指数与ETF实操选型指南' },
          { text: '大宗商品价格驱动与投资框架', link: '/大宗商品价格驱动与投资框架' },
          { text: '黄金价格驱动因素与配置框架', link: '/黄金价格驱动因素与配置框架' },
          { text: '宏观数据与周期快照', link: '/宏观数据与周期快照' }
        ]
      },
      {
        text: '四、A/H 市场实战',
        collapsed: true,
        items: [
          { text: 'A股市场生态、资金结构与风格轮动框架', link: '/A股市场生态、资金结构与风格轮动框架' },
          { text: 'A股周期股、红利股与科技成长股的差异化实战打法', link: '/A股周期股、红利股与科技成长股的差异化实战打法' },
          { text: '港股通与离岸中资股实战避坑指南', link: '/港股通与离岸中资股实战避坑指南' },
          { text: 'A股二十年牛熊周期复盘与泡沫解剖', link: '/A股二十年牛熊周期复盘与泡沫解剖' },
          { text: '可转债投资与事件驱动套利实操指南', link: '/可转债投资与事件驱动套利实操指南' },
          { text: '股指期货基差与ETF期权基础应用', link: '/股指期货基差与ETF期权基础应用' }
        ]
      },
      {
        text: '五、组合、交易纪律与行为金融',
        collapsed: true,
        items: [
          { text: '卖出艺术、持仓跟踪与动态换股框架', link: '/卖出艺术、持仓跟踪与动态换股框架' },
          { text: '资金负债端管理、两融杠杆真相与低风险现金增强', link: '/资金负债端管理、两融杠杆真相与低风险现金增强' },
          { text: '投资组合构建与行为金融学', link: '/投资组合构建与行为金融学' },
          { text: '组合数学与收益归因', link: '/组合数学与收益归因' },
          { text: '股票投资技术分析总论', link: '/股票投资技术分析总论' },
          { text: '回测方法与市场状态判别', link: '/回测方法与市场状态判别' },
          { text: '价格结构与筹码估计', link: '/价格结构与筹码估计' },
          { text: '移动平均线技术分析详解', link: '/移动平均线技术分析详解' },
          { text: 'MACD技术分析详解', link: '/MACD技术分析详解' },
          { text: 'RSI技术分析详解', link: '/RSI技术分析详解' },
          { text: '布林带技术分析详解', link: '/布林带技术分析详解' },
          { text: '成交量技术分析详解', link: '/成交量技术分析详解' },
          { text: '投资研究工作流、去噪信息源与收益归因指南', link: '/投资研究工作流、去噪信息源与收益归因指南' },
          { text: '宏观事件下的交易纪律与资产配置', link: '/宏观事件下的交易纪律与资产配置' }
        ]
      },
      {
        text: '六、真实案例复盘',
        collapsed: false,
        items: [
          { text: '康美药业与康得新财务排雷复盘', link: '/cases/康美药业与康得新财务排雷复盘' },
          { text: '2021核心资产泡沫与反向估值复盘', link: '/cases/2021核心资产泡沫与反向估值复盘' },
          { text: '硬科技与亏损期创新药估值实战', link: '/cases/硬科技与亏损期创新药估值实战' },
          { text: '高股息红利与港股通税后算账实战', link: '/cases/高股息红利与港股通税后算账实战' },
          { text: '银行股PB-ROE深度解剖与不良率排雷', link: '/cases/银行股PB-ROE深度解剖与不良率排雷' },
          { text: '低价可转债违约排雷复盘', link: '/cases/低价可转债违约排雷复盘' }
        ]
      },
      {
        text: '七、总纲、索引与模板',
        collapsed: true,
        items: [
          { text: '资产定价总纲', link: '/资产定价总纲' },
          { text: '完整投资决策全链条算例', link: '/完整投资决策全链条算例' },
          { text: '阅读顺序', link: '/学习路线' },
          { text: '口径与阈值对照表', link: '/口径与阈值对照表' },
          { text: '术语表', link: '/术语表' },
          { text: '新手FAQ', link: '/新手FAQ' },
          { text: '个人投资宪章（IPS）模板', link: '/templates/个人投资宪章IPS模板' },
          { text: '股票核心假设监控卡片', link: '/templates/股票核心假设监控卡片' },
          { text: '交易日志与年度收益归因表（CSV）', link: `${base}templates/交易日志与年度收益归因表.csv` }
        ]
      }
    ]
  }
})
