<script setup lang="ts">
import { computed } from 'vue'
import { useData, useRoute, withBase } from 'vitepress'
import {
  LESSONS_BY_PATH,
  MAINLINE_ORDER,
  resolvePrerequisiteLink
} from '../../curriculum'

const { page, site } = useData()
const route = useRoute()

const normalizedPath = computed(() => {
  const base = site.value.base.replace(/\/$/, '')
  let raw = route.path
  try {
    raw = decodeURIComponent(raw)
  } catch {
    // Keep the raw path if it contains malformed percent-encoding
  }
  let path = raw.replace(/\.html$/, '').replace(/\/$/, '')
  if (base && path.startsWith(base + '/')) path = path.slice(base.length)
  return path
})
const lesson = computed(() => LESSONS_BY_PATH[normalizedPath.value] ?? null)
const stage = computed(() => lesson.value?.stage ?? null)
const isMainline = computed(() => lesson.value?.kind === 'mainline')
const mainlineNumber = computed(() => MAINLINE_ORDER.indexOf(normalizedPath.value) + 1)

const frontmatter = computed(() => (page.value.frontmatter ?? {}) as Record<string, unknown>)
const level = computed(() =>
  typeof frontmatter.value.level === 'string' ? frontmatter.value.level : ''
)
const minutes = computed(() => {
  const value = Number(frontmatter.value.minutes)
  return Number.isFinite(value) && value > 0 ? value : 0
})
const outcomes = computed(() =>
  Array.isArray(frontmatter.value.outcomes)
    ? frontmatter.value.outcomes.filter(
        (item: unknown): item is string => typeof item === 'string' && item.trim() !== ''
      )
    : []
)
const prerequisites = computed(() =>
  Array.isArray(frontmatter.value.prerequisites)
    ? frontmatter.value.prerequisites.filter(
        (item: unknown): item is string => typeof item === 'string' && item.trim() !== ''
      )
    : []
)
const prereqLinks = computed(() =>
  prerequisites.value
    .map((raw) => {
      const key = resolvePrerequisiteLink(raw, normalizedPath.value)
      return {
        label: raw.replace(/^.*\//, '').replace(/\.(md|html)$/, ''),
        href: withBase(key),
        key
      }
    })
    .filter((item) => item.key in LESSONS_BY_PATH)
)
</script>

<template>
  <div v-if="lesson && stage" class="lesson-header" :class="{ 'is-mainline': isMainline }">
    <div class="lesson-header-meta">
      <span class="lesson-stage-badge">{{ stage.id }} · {{ stage.title }}</span>
      <template v-if="isMainline">
        <span v-if="level" class="lesson-pill">{{ level }}</span>
        <span v-if="minutes" class="lesson-pill">预计 {{ minutes }} 分钟</span>
        <span class="lesson-pill lesson-progress">
          主线第 {{ mainlineNumber }} / {{ MAINLINE_ORDER.length }} 课
        </span>
      </template>
    </div>

    <template v-if="isMainline">
      <div v-if="outcomes.length" class="lesson-outcomes">
        <div class="lesson-header-label">学完本课，你将能够：</div>
        <ul>
          <li v-for="(item, index) in outcomes.slice(0, 3)" :key="index">{{ item }}</li>
        </ul>
      </div>
      <div v-if="prereqLinks.length" class="lesson-prereqs">
        <span class="lesson-header-label">先修：</span>
        <template v-for="(item, index) in prereqLinks" :key="index">
          <span v-if="index > 0"> · </span>
          <a :href="item.href">{{ item.label }}</a>
        </template>
      </div>
    </template>
  </div>
</template>

<style scoped>
.lesson-header {
  margin-bottom: 24px;
  padding: 14px 18px;
  border-radius: 10px;
  border: 1px solid var(--vp-c-divider);
  border-left: 3px solid var(--vp-c-brand-1);
  background: var(--vp-c-bg-soft);
  font-size: 0.88rem;
}
.lesson-header-meta {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}
.lesson-stage-badge {
  padding: 3px 10px;
  border-radius: 6px;
  background: var(--vp-c-brand-soft);
  color: var(--vp-c-brand-1);
  font-weight: 600;
}
.lesson-pill {
  padding: 3px 9px;
  border-radius: 6px;
  border: 1px solid var(--vp-c-divider);
  color: var(--vp-c-text-2);
}
.lesson-progress {
  color: var(--vp-c-text-1);
  font-weight: 500;
}
.lesson-header-label {
  color: var(--vp-c-text-2);
  font-weight: 600;
}
.lesson-outcomes {
  margin-top: 12px;
  color: var(--vp-c-text-1);
}
.lesson-outcomes ul {
  margin: 6px 0 0;
  padding-left: 20px;
}
.lesson-outcomes li {
  margin: 2px 0;
}
.lesson-prereqs {
  margin-top: 10px;
  color: var(--vp-c-text-2);
}
.lesson-prereqs a {
  color: var(--vp-c-brand-1);
  text-decoration: none;
}
.lesson-prereqs a:hover {
  text-decoration: underline;
}
</style>
