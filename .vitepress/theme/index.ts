import { h } from 'vue'
import DefaultTheme from 'vitepress/theme'
import type { Theme } from 'vitepress'
import InvestCalculators from './components/InvestCalculators.vue'
import DocStarBanner from './components/DocStarBanner.vue'
import './style.css'

export default {
  extends: DefaultTheme,
  Layout() {
    return h(DefaultTheme.Layout, null, {
      'doc-after': () => h(DocStarBanner)
    })
  },
  enhanceApp({ app }) {
    app.component('InvestCalculators', InvestCalculators)
  }
} satisfies Theme
