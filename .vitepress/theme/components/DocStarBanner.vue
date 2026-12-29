<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import { useData, useRoute, withBase } from 'vitepress'
import {
  LESSONS_BY_PATH,
  MAINLINE_ORDER,
  curriculum,
  docPathToKey,
  nextMainlineLesson
} from '../../curriculum'
import { exportLearningCard } from './exportLearningCard'

const repoUrl = 'https://github.com/rodson/learn-economics'
const discussionsUrl = 'https://github.com/rodson/learn-economics/discussions'
const releasesUrl = 'https://github.com/rodson/learn-economics/releases'

const STORAGE_KEY = 'learn-economics-progress-v2'
const LEGACY_KEY = 'learn-economics-read-pages-v1'

interface ProgressState {
  startedAt: string
  readPaths: string[]
}

const today = () => new Date().toISOString().slice(0, 10)
const { site } = useData()
const route = useRoute()
const readSet = ref<string[]>([])
const startedAt = ref<string>(today())
const exportFeedback = ref('')
let feedbackTimer: number | undefined

const base = computed(() => site.value.base.replace(/\/$/, ''))
const normalizePath = (raw: string): string => {
  let path = decodeURIComponent(raw).replace(/\.html$/, '').replace(/\/$/, '')
  if (base.value && path.startsWith(base.value + '/')) path = path.slice(base.value.length)
  return path
}

const normalizedPath = computed(() => normalizePath(route.path))
const lesson = computed(() => LESSONS_BY_PATH[normalizedPath.value] ?? null)
const isMainline = computed(() => lesson.value?.kind === 'mainline')
const isRead = computed(() => readSet.value.includes(normalizedPath.value))

const doneSet = computed(() => new Set(readSet.value))
const mainlineTotal = MAINLINE_ORDER.length
const mainlineDone = computed(() => MAINLINE_ORDER.filter((key) => doneSet.value.has(key)).length)
const mainlinePct = computed(() =>
  mainlineTotal > 0 ? Math.round((mainlineDone.value / mainlineTotal) * 100) : 0
)

const stageProgress = computed(() =>
  curriculum.stages.map((stage) => ({
    id: stage.id,
    done: stage.mainline.filter((path) => doneSet.value.has(docPathToKey(path))).length,
    total: stage.mainline.length
  }))
)

const nextLessonKey = computed(() => {
  const afterCurrent = nextMainlineLesson(normalizedPath.value)
  if (afterCurrent) return afterCurrent
  return MAINLINE_ORDER.find(
    (key) => key !== normalizedPath.value && !doneSet.value.has(key)
  ) ?? null
})
const nextLessonTitle = computed(() => nextLessonKey.value?.replace(/^.*\//, '') ?? '')
const nextLessonHref = computed(() => (nextLessonKey.value ? withBase(nextLessonKey.value) : ''))

const saveProgress = () => {
  if (typeof window === 'undefined') return
  try {
    const state: ProgressState = { startedAt: startedAt.value, readPaths: readSet.value }
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state))
  } catch {
    // Ignore storage quota / privacy mode errors
  }
}

const loadProgress = () => {
  if (typeof window === 'undefined') return
  try {
    const raw = localStorage.getItem(STORAGE_KEY)
    if (raw) {
      const parsed = JSON.parse(raw) as Partial<ProgressState>
      readSet.value = Array.isArray(parsed.readPaths)
        ? parsed.readPaths
            .filter((item): item is string => typeof item === 'string')
            .map(normalizePath)
        : []
      startedAt.value =
        typeof parsed.startedAt === 'string' && parsed.startedAt ? parsed.startedAt : today()
      return
    }
    // First load of v2: migrate paths read under the legacy v1 key.
    const legacy = localStorage.getItem(LEGACY_KEY)
    if (legacy) {
      const parsed = JSON.parse(legacy)
      if (Array.isArray(parsed)) {
        readSet.value = parsed
          .filter((item): item is string => typeof item === 'string')
          .map(normalizePath)
      }
    }
    startedAt.value = today()
    saveProgress()
  } catch {
    // Ignore storage quota / privacy mode errors
  }
}

const toggleRead = () => {
  const path = normalizedPath.value
  if (!path) return
  readSet.value = readSet.value.includes(path)
    ? readSet.value.filter((item) => item !== path)
    : [...readSet.value, path]
  saveProgress()
}

const handleExport = () => {
  const ok = exportLearningCard({
    completed: mainlineDone.value,
    total: mainlineTotal,
    stageProgress: stageProgress.value.map(({ id, done, total }) => ({ id, done, total })),
    startedAt: startedAt.value
  })
  if (feedbackTimer !== undefined) window.clearTimeout(feedbackTimer)
  exportFeedback.value = ok ? '🖼️ 已导出学习成果卡 PNG' : '⚠️ 导出失败，请重试或换用支持 Canvas 的浏览器'
  feedbackTimer = window.setTimeout(() => {
    exportFeedback.value = ''
    feedbackTimer = undefined
  }, 2400)
}

onMounted(loadProgress)
watch(() => route.path, loadProgress)
</script>

<template>
  <div class="doc-star-banner">
    <div class="doc-progress-row">
      <div class="doc-progress-meta">
        <span>
          🎯 主线通关进度（本地浏览器保存）：<strong>{{ mainlineDone }} / {{ mainlineTotal }}</strong> 课（{{ mainlinePct }}%）
        </span>
        <div class="doc-progress-track">
          <div class="doc-progress-fill" :style="{ width: `${mainlinePct}%` }"></div>
        </div>
      </div>
      <div class="doc-progress-actions">
        <button
          v-if="isMainline"
          type="button"
          class="doc-read-btn"
          :class="{ done: isRead }"
          @click="toggleRead"
        >
          {{ isRead ? '✅ 已打卡本篇（点击取消）' : '☑️ 标记本篇已学完' }}
        </button>
        <a
          v-if="nextLessonKey"
          class="doc-next-btn"
          :href="nextLessonHref"
          :title="'下一课：' + nextLessonTitle"
        >
          下一课：{{ nextLessonTitle }} →
        </a>
        <button type="button" class="doc-export-btn" @click="handleExport">
          🖼️ 导出学习成果卡 PNG
        </button>
      </div>
    </div>

    <div class="doc-stage-progress">
      <div class="doc-stage-heading">分阶段进度 · 主线 {{ mainlineTotal }} 课 = 100% 通关</div>
      <div class="doc-stage-grid">
        <div v-for="stage in stageProgress" :key="stage.id" class="doc-stage-item">
          <div class="doc-stage-label">
            <span class="doc-stage-id">{{ stage.id }}</span>
            <span>{{ stage.done }} / {{ stage.total }}</span>
          </div>
          <div class="doc-stage-track">
            <div
              class="doc-stage-fill"
              :style="{
                width: `${stage.total > 0 ? Math.round((stage.done / stage.total) * 100) : 0}%`
              }"
            ></div>
          </div>
        </div>
      </div>
      <div v-if="exportFeedback" class="doc-export-feedback">{{ exportFeedback }}</div>
    </div>

    <div class="doc-star-row">
      <div class="doc-star-text">
        <div class="doc-star-title">这套开源手册对你的投资研究有帮助吗？</div>
        <div class="doc-star-desc">
          不喊单、无付费群、持续迭代。欢迎收藏防走丢，或下载离线 EPUB / PDF 电子书。
        </div>
      </div>
      <div class="doc-star-actions">
        <a class="doc-star-btn" :href="repoUrl" target="_blank" rel="noopener noreferrer">
          ⭐ 收藏课程，持续追更
        </a>
        <a class="doc-star-btn" :href="releasesUrl" target="_blank" rel="noopener noreferrer">
          📥 下载 EPUB / PDF
        </a>
        <a class="doc-star-btn" :href="discussionsUrl" target="_blank" rel="noopener noreferrer">
          💬 参与实盘讨论
        </a>
      </div>
    </div>
  </div>
</template>

<style scoped>
.doc-star-banner {
  margin-top: 36px;
  padding: 18px 20px;
  border-radius: 12px;
  border: 1px solid var(--vp-c-divider);
  background: var(--vp-c-bg-soft);
  display: flex;
  flex-direction: column;
  gap: 16px;
}
.doc-progress-row {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding-bottom: 14px;
  border-bottom: 1px dashed var(--vp-c-divider);
}
.doc-progress-meta {
  flex: 1 1 280px;
  display: flex;
  flex-direction: column;
  gap: 6px;
  font-size: 0.84rem;
  color: var(--vp-c-text-2);
}
.doc-progress-meta strong {
  color: var(--vp-c-brand-1);
}
.doc-progress-track {
  width: 100%;
  height: 7px;
  border-radius: 999px;
  background: var(--vp-c-divider);
  overflow: hidden;
}
.doc-progress-fill {
  height: 100%;
  border-radius: 999px;
  background: linear-gradient(90deg, #059669, #34d399);
  transition: width 0.25s ease;
}
.doc-progress-actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}
.doc-read-btn,
.doc-export-btn,
.doc-next-btn {
  display: inline-flex;
  align-items: center;
  padding: 6px 13px;
  border-radius: 8px;
  border: 1px solid var(--vp-c-divider);
  background: var(--vp-c-bg);
  color: var(--vp-c-text-1);
  font-size: 0.83rem;
  font-weight: 500;
  cursor: pointer;
  text-decoration: none;
  transition: all 0.15s ease;
}
.doc-read-btn:hover,
.doc-export-btn:hover {
  border-color: var(--vp-c-brand-1);
  color: var(--vp-c-brand-1);
}
.doc-read-btn.done {
  background: rgba(16, 185, 129, 0.14);
  border-color: #10b981;
  color: #059669;
  font-weight: 600;
}
:global(.dark) .doc-read-btn.done {
  color: #34d399;
}
.doc-next-btn {
  background: #059669;
  border-color: #059669;
  color: #ffffff;
  font-weight: 600;
  max-width: 320px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.doc-next-btn:hover {
  background: #047857;
  border-color: #047857;
  color: #ffffff;
}
.doc-stage-progress {
  padding-bottom: 14px;
  border-bottom: 1px dashed var(--vp-c-divider);
}
.doc-stage-heading {
  margin-bottom: 10px;
  font-size: 0.84rem;
  font-weight: 600;
  color: var(--vp-c-text-2);
}
.doc-stage-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 10px;
}
.doc-stage-item {
  padding: 8px 10px;
  border-radius: 8px;
  border: 1px solid var(--vp-c-divider);
  background: var(--vp-c-bg);
}
.doc-stage-label {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 6px;
  font-size: 0.78rem;
  color: var(--vp-c-text-2);
}
.doc-stage-id {
  font-weight: 700;
  color: var(--vp-c-brand-1);
}
.doc-stage-track {
  height: 5px;
  border-radius: 999px;
  background: var(--vp-c-divider);
  overflow: hidden;
}
.doc-stage-fill {
  height: 100%;
  border-radius: 999px;
  background: linear-gradient(90deg, #059669, #34d399);
  transition: width 0.25s ease;
}
.doc-export-feedback {
  margin-top: 8px;
  font-size: 0.8rem;
  color: var(--vp-c-brand-1);
}
.doc-star-row {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
}
.doc-star-title {
  font-size: 0.98rem;
  font-weight: 600;
  color: var(--vp-c-text-1);
}
.doc-star-desc {
  margin-top: 4px;
  font-size: 0.85rem;
  color: var(--vp-c-text-2);
}
.doc-star-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}
.doc-star-btn {
  display: inline-flex;
  align-items: center;
  padding: 7px 13px;
  border-radius: 8px;
  font-size: 0.84rem;
  font-weight: 500;
  text-decoration: none;
  border: 1px solid var(--vp-c-divider);
  background: var(--vp-c-bg);
  color: var(--vp-c-text-1);
  transition: border-color 0.15s ease, color 0.15s ease;
}
.doc-star-btn:hover {
  border-color: var(--vp-c-brand-1);
  color: var(--vp-c-brand-1);
}
</style>
