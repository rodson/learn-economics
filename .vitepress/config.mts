import { defineConfig } from 'vitepress'

export default defineConfig({
  base: '/learn-economics/',
  lang: 'zh-CN',
  title: 'Learn Economics',
  description: '写给理性投资者与程序员的宏观经济学与 A 股/港股投资全栈开源手册',
  lastUpdated: true,
  cleanUrls: true,
  srcExclude: ['README.md', 'node_modules/**'],
  markdown: {
    math: true
  },
  head: [
    ['meta', { name: 'theme-color', content: '#10b981' }],
    ['meta', { property: 'og:title', content: 'Learn Economics · 宏观经济与 A 股投资全栈开源手册' }],
    ['meta', { property: 'og:description', content: '37 篇常青方法论 + 1 篇实时宏观快照 + 交互式估值/两融/港股通计算器 + 可复制实盘模板' }]
  ],
  themeConfig: {
    siteTitle: 'Learn Economics',
    nav: [
      { text: '首页', link: '/' },
      { text: '入门起点', link: '/股票涨跌的底层原理' },
      { text: 'A 股实战', link: '/A股市场生态、资金结构与风格轮动框架' },
      { text: '交互计算器', link: '/tools/投资计算器' },
      {
        text: '实战模板',
        items: [
          { text: '个人投资宪章（IPS）模板', link: '/templates/个人投资宪章IPS模板' },
          { text: '股票核心假设监控卡片', link: '/templates/股票核心假设监控卡片' }
        ]
      },
      { text: '宏观快照', link: '/宏观数据与周期快照' }
    ],
    search: {
      provider: 'local',
      options: {
        translations: {
          button: {
            buttonText: '搜索笔记与指标',
            buttonAriaLabel: '搜索笔记与指标'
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
      label: '本页目录'
    },
    docFooter: {
      prev: '上一篇',
      next: '下一篇'
    },
    lastUpdated: {
      text: '最近更新'
    },
    returnToTopLabel: '返回顶部',
    sidebarMenuLabel: '目录导航',
    darkModeSwitchLabel: '外观主题',
    editLink: {
      pattern: 'https://github.com/rodson/learn-economics/edit/main/:path',
      text: '在 GitHub 上纠错或改进本页'
    },
    socialLinks: [
      { icon: 'github', link: 'https://github.com/rodson/learn-economics' }
    ],
    footer: {
      message: '基于 CC BY-NC-SA 4.0 协议开源共享 · 所有内容仅为学习笔记，不构成任何投资建议',
      copyright: 'Copyright © Learn Economics Contributors'
    },
    sidebar: [
      {
        text: '🛠️ 实战工具与模板',
        collapsed: false,
        items: [
          { text: '交互式投资计算器（四合一）', link: '/tools/投资计算器' },
          { text: '个人投资宪章（IPS）模板', link: '/templates/个人投资宪章IPS模板' },
          { text: '股票核心假设监控卡片', link: '/templates/股票核心假设监控卡片' }
        ]
      },
      {
        text: '一、底层认知与长周期框架',
        collapsed: false,
        items: [
          { text: '1. 股票涨跌的底层原理', link: '/股票涨跌的底层原理' },
          { text: '2. 康波周期理论', link: '/康波周期理论' }
        ]
      },
      {
        text: '二、宏观数据基础：通胀、就业与财政',
        collapsed: false,
        items: [
          { text: '3. CPI与PPI通胀传导与资产定价', link: '/CPI与PPI通胀传导与资产定价' },
          { text: '4. 非农就业数据（NFP）深度解析', link: '/非农就业数据（NFP）深度解析' },
          { text: '5. 财政政策、主权债务与财政主导机制', link: '/财政政策、主权债务与财政主导机制' }
        ]
      },
      {
        text: '三、央行、利率、信用与全球流动性',
        collapsed: false,
        items: [
          { text: '6. 美联储如何根据CPI、PPI与非农决策', link: '/美联储如何根据CPI、PPI与非农决策' },
          { text: '7. 美联储利率政策与美债收益率', link: '/美联储利率政策与美债收益率' },
          { text: '8. 美联储资产负债表与流动性机制', link: '/美联储资产负债表与流动性机制' },
          { text: '9. 中国宏观经济、信用周期与流动性框架', link: '/中国宏观经济、信用周期与流动性框架' },
          { text: '10. 信用周期、信用利差与金融危机传导机制', link: '/信用周期、信用利差与金融危机传导机制' },
          { text: '11. 汇率定价、美元潮汐与全球套息交易', link: '/汇率定价、美元潮汐与全球套息交易' }
        ]
      },
      {
        text: '四、大类资产定价与工具框架',
        collapsed: false,
        items: [
          { text: '12. 债券投资与固收配置实操指南', link: '/债券投资与固收配置实操指南' },
          { text: '13. 宽基指数与ETF实操选型指南', link: '/宽基指数与ETF实操选型指南' },
          { text: '14. 大宗商品价格驱动与投资框架', link: '/大宗商品价格驱动与投资框架' },
          { text: '15. 黄金价格驱动因素与配置框架', link: '/黄金价格驱动因素与配置框架' }
        ]
      },
      {
        text: '五、中观行业与基本面分析',
        collapsed: false,
        items: [
          { text: '16. 中观行业研究与产能周期投资框架', link: '/中观行业研究与产能周期投资框架' },
          { text: '17. 基本面选股与商业分析框架', link: '/基本面选股与商业分析框架' },
          { text: '18. 企业护城河评估与动态跟踪', link: '/企业护城河评估与动态跟踪' },
          { text: '19. 年报快速阅读与财务排雷指南', link: '/年报快速阅读与财务排雷指南' },
          { text: '20. 股票估值方法与安全边际', link: '/股票估值方法与安全边际' }
        ]
      },
      {
        text: '六、A 股与港股本土实战与进阶工具',
        collapsed: false,
        items: [
          { text: '21. A股市场生态、资金结构与风格轮动框架', link: '/A股市场生态、资金结构与风格轮动框架' },
          { text: '22. A股二十年牛熊周期复盘与泡沫解剖', link: '/A股二十年牛熊周期复盘与泡沫解剖' },
          { text: '23. A股周期股、红利股与科技成长股的差异化实战打法', link: '/A股周期股、红利股与科技成长股的差异化实战打法' },
          { text: '24. 港股通与离岸中资股实战避坑指南', link: '/港股通与离岸中资股实战避坑指南' },
          { text: '25. 可转债投资与事件驱动套利实操指南', link: '/可转债投资与事件驱动套利实操指南' },
          { text: '26. 股指期货基差与ETF期权基础应用', link: '/股指期货基差与ETF期权基础应用' }
        ]
      },
      {
        text: '七、技术分析：指标与择时',
        collapsed: true,
        items: [
          { text: '27. 股票投资技术分析总论', link: '/股票投资技术分析总论' },
          { text: '28. 移动平均线技术分析详解', link: '/移动平均线技术分析详解' },
          { text: '29. MACD技术分析详解', link: '/MACD技术分析详解' },
          { text: '30. RSI技术分析详解', link: '/RSI技术分析详解' },
          { text: '31. 布林带技术分析详解', link: '/布林带技术分析详解' },
          { text: '32. 成交量技术分析详解', link: '/成交量技术分析详解' }
        ]
      },
      {
        text: '八、账户级实战：买卖闭环与行为金融',
        collapsed: false,
        items: [
          { text: '33. 卖出艺术、持仓跟踪与动态换股框架', link: '/卖出艺术、持仓跟踪与动态换股框架' },
          { text: '34. 投资研究工作流、去噪信息源与收益归因指南', link: '/投资研究工作流、去噪信息源与收益归因指南' },
          { text: '35. 资金负债端管理、两融杠杆真相与低风险现金增强', link: '/资金负债端管理、两融杠杆真相与低风险现金增强' },
          { text: '36. 宏观事件下的交易纪律与资产配置', link: '/宏观事件下的交易纪律与资产配置' },
          { text: '37. 投资组合构建与行为金融学', link: '/投资组合构建与行为金融学' }
        ]
      },
      {
        text: '附：实时市场跟踪',
        collapsed: false,
        items: [
          { text: '38. 宏观数据与周期快照', link: '/宏观数据与周期快照' }
        ]
      }
    ]
  }
})
