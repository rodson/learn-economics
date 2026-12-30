<script setup lang="ts">
import { computed } from 'vue'
import { useData } from 'vitepress'

const { page } = useData()
const editUrl = computed(
  () => `https://github.com/rodson/learn-economics/edit/main/docs/${page.value.relativePath}`
)
</script>

<template>
  <div class="doc-repo-cta">
    <span class="doc-repo-cta-label">这篇文档</span>
    <a href="https://github.com/rodson/learn-economics/stargazers" target="_blank" rel="noopener">有用请点 ⭐ Star</a>
    <span class="doc-repo-cta-sep" aria-hidden="true">·</span>
    <a :href="editUrl" target="_blank" rel="noopener">发现错漏，直接纠错</a>
    <span class="doc-repo-cta-sep" aria-hidden="true">·</span>
    <a href="https://github.com/rodson/learn-economics/discussions" target="_blank" rel="noopener">去 Discussions 提问</a>
  </div>
</template>
