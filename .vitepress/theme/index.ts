import DefaultTheme from 'vitepress/theme'
import type { Theme } from 'vitepress'
import InvestCalculators from './components/InvestCalculators.vue'
import './style.css'

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    app.component('InvestCalculators', InvestCalculators)
  }
} satisfies Theme
