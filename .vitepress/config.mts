import { existsSync } from 'node:fs'
import { defineConfig } from 'vitepress'
import type { DefaultTheme } from 'vitepress'
import { curriculum, docPathToKey } from './curriculum'

type CurriculumSidebarItem = DefaultTheme.SidebarItem & { required?: boolean }

// During the staged rollout, manifest lessons whose files land in Tasks 5a/5b are
// linked from the roadmap page before they exist; ignore only those exact links.
const pendingLessonLinks = new Set(
  curriculum.stages
    .flatMap((stage) => [...stage.mainline, ...stage.deepDives, ...stage.cases])
    .filter((path) => !existsSync(new URL(`../${path}`, import.meta.url)))
    .map(docPathToKey)
)

const titleFromPath = (path: string): string =>
  docPathToKey(path).replace(/^.*\//, '')

const curriculumSidebar: CurriculumSidebarItem[] = curriculum.stages.map((stage) => {
  const entries: Array<{ path: string; required: boolean }> = [
    ...stage.mainline.map((path) => ({ path, required: true })),
    ...stage.deepDives.map((path) => ({ path, required: false })),
    ...stage.cases.map((path) => ({ path, required: false }))
  ]
  return {
    text: `${stage.id} · ${stage.title}`,
    collapsed: false,
    items: entries.map(({ path, required }) => ({
      text: required ? `✅ ${titleFromPath(path)}` : titleFromPath(path),
      link: docPathToKey(path),
      required
    }))
  }
})

export default defineConfig({
  srcDir: 'docs',
  base: '/learn-economics/',
  lang: 'zh-CN',
  title: 'Learn Economics',
  description: '写给理性投资者与程序员的宏观经济学与 A 股/港股投资全栈开源手册',
  lastUpdated: true,
  cleanUrls: true,
  sitemap: {
    hostname: 'https://rodson.github.io/learn-economics/'
  },
  markdown: {
    math: true
  },
  ignoreDeadLinks:
    pendingLessonLinks.size > 0
      ? [(link: string) => pendingLessonLinks.has(decodeURIComponent(link))]
      : false,
  head: [
    ['meta', { name: 'theme-color', content: '#10b981' }],
    ['meta', { property: 'og:type', content: 'website' }],
    ['meta', { property: 'og:url', content: 'https://rodson.github.io/learn-economics/' }],
    ['meta', { property: 'og:title', content: 'Learn Economics · 宏观经济与 A 股/港股投资全栈开源操作系统' }],
    [
      'meta',
      {
        property: 'og:description',
        content:
          '37 篇常青方法论 + 6 篇真实公司案例解剖 + 中美宏观双温度计自动看板 + 六合一交互计算器（支持导出 PNG 体检卡）+ 程序员 Python 投研脚本'
      }
    ],
    ['meta', { property: 'og:image', content: 'https://rodson.github.io/learn-economics/social-preview.png' }],
    ['meta', { name: 'twitter:card', content: 'summary_large_image' }],
    ['meta', { name: 'twitter:title', content: 'Learn Economics · 宏观经济与 A 股/港股投资全栈开源手册' }],
    [
      'meta',
      {
        name: 'twitter:description',
        content: '不喊单、无付费群：用第一性原理、数学算例、真实公司复盘与开源工具，建立经得起牛熊检验的个人投资体系。'
      }
    ],
    ['meta', { name: 'twitter:image', content: 'https://rodson.github.io/learn-economics/social-preview.png' }]
  ],
  themeConfig: {
    siteTitle: 'Learn Economics',
    nav: [
      { text: '首页', link: '/' },
      { text: '学习路线', link: '/学习路线' },
      { text: '术语表', link: '/术语表' },
      { text: '入门起点', link: '/股票涨跌的底层原理' },
      {
        text: '实战解剖室',
        items: [
          { text: '1. 康美与康得新财务排雷复盘', link: '/cases/康美药业与康得新财务排雷复盘' },
          { text: '2. 2021 核心资产与光伏反向估值', link: '/cases/2021核心资产泡沫与反向估值复盘' },
          { text: '3. 高股息红利与港股通税后算账', link: '/cases/高股息红利与港股通税后算账实战' },
          { text: '4. 银行股 PB-ROE 与不良率排雷', link: '/cases/银行股PB-ROE深度解剖与不良率排雷' },
          { text: '5. 低价可转债违约排雷复盘', link: '/cases/低价可转债违约排雷复盘' },
          { text: '6. 硬科技与亏损期创新药估值', link: '/cases/硬科技与亏损期创新药估值实战' }
        ]
      },
      { text: '交互计算器', link: '/tools/投资计算器' },
      {
        text: '实战模板',
        items: [
          { text: '个人投资宪章（IPS）模板', link: '/templates/个人投资宪章IPS模板' },
          { text: '股票核心假设监控卡片', link: '/templates/股票核心假设监控卡片' }
        ]
      },
      { text: '双温度计', link: '/宏观数据与周期快照' }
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
      pattern: 'https://github.com/rodson/learn-economics/edit/main/docs/:path',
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
      ...curriculumSidebar,
      {
        text: '新工具书',
        collapsed: false,
        items: [
          { text: '术语表', link: '/术语表' },
          { text: '新手FAQ', link: '/新手FAQ' },
          { text: '学习路线', link: '/学习路线' }
        ]
      }
    ]
  }
})
