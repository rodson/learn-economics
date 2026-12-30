import { h } from 'vue'
import DefaultTheme from 'vitepress/theme'
import type { Theme } from 'vitepress'
import './style.css'
import ReadingProgress from './components/ReadingProgress.vue'
import BackToTop from './components/BackToTop.vue'
import ReadingSettings from './components/ReadingSettings.vue'
import DocRepoCta from './components/DocRepoCta.vue'

export default {
  extends: DefaultTheme,
  Layout: () =>
    h(DefaultTheme.Layout, null, {
      'layout-top': () => h(ReadingProgress),
      'layout-bottom': () => h(BackToTop),
      'doc-after': () => h(DocRepoCta),
      'aside-outline-before': () => h(ReadingSettings)
    })
} satisfies Theme
