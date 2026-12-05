<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import { useRoute } from 'vitepress'

const repoUrl = 'https://github.com/rodson/learn-economics'
const discussionsUrl = 'https://github.com/rodson/learn-economics/discussions'
const releasesUrl = 'https://github.com/rodson/learn-economics/releases'

const STORAGE_KEY = 'learn-economics-read-pages-v1'
const TOTAL_TRACKABLE = 44 // 38 篇主线笔记 + 6 篇实战解剖

const route = useRoute()
const readSet = ref<string[]>([])

const normalizedPath = computed(() => decodeURIComponent(route.path).replace(/\.html$/, '').replace(/\/$/, ''))
const isRead = computed(() => readSet.value.includes(normalizedPath.value))
const readCount = computed(() => readSet.value.length)
const progressPct = computed(() => Math.min(100, Math.round((readCount.value / TOTAL_TRACKABLE) * 100)))

const loadProgress = () => {
  if (typeof window === 'undefined') return
  try {
    const raw = localStorage.getItem(STORAGE_KEY)
    if (raw) {
      const parsed = JSON.parse(raw)
      if (Array.isArray(parsed)) readSet.value = parsed.filter((x) => typeof x === 'string')
    }
  } catch {
    // Ignore storage quota / privacy mode errors
  }
}

const toggleRead = () => {
  const path = normalizedPath.value
  if (!path) return
  if (readSet.value.includes(path)) {
    readSet.value = readSet.value.filter((p) => p !== path)
  } else {
    readSet.value = [...readSet.value, path]
  }
  if (typeof window !== 'undefined') {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(readSet.value))
    } catch {
      // Ignore storage errors
    }
  }
}

onMounted(loadProgress)
watch(() => route.path, loadProgress)
</script>

<template>
  <div class="doc-star-banner">
    <div class="doc-progress-row">
      <div class="doc-progress-meta">
        <span>📚 个人系统学习进度（本地浏览器保存）：<strong>{{ readCount }} / {{ TOTAL_TRACKABLE }}</strong> 篇（{{ progressPct }}%）</span>
        <div class="doc-progress-track">
          <div class="doc-progress-fill" :style="{ width: `${progressPct}%` }"></div>
        </div>
      </div>
      <button type="button" class="doc-read-btn" :class="{ done: isRead }" @click="toggleRead">
        {{ isRead ? '✅ 已打卡本篇（点击取消）' : '☑️ 标记本篇已学完' }}
      </button>
    </div>

    <div class="doc-star-row">
      <div class="doc-star-text">
        <div class="doc-star-title">这套开源手册对你的投资研究有帮助吗？</div>
        <div class="doc-star-desc">
          不喊单、无付费群、持续迭代。欢迎点一个 Star 收藏防走丢，或下载离线 EPUB / PDF 电子书。
        </div>
      </div>
      <div class="doc-star-actions">
        <a class="doc-star-btn primary" :href="repoUrl" target="_blank" rel="noopener noreferrer">
          ⭐ GitHub Star 支持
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
.doc-read-btn {
  padding: 6px 13px;
  border-radius: 8px;
  border: 1px solid var(--vp-c-divider);
  background: var(--vp-c-bg);
  color: var(--vp-c-text-1);
  font-size: 0.83rem;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.15s ease;
}
.doc-read-btn:hover {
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
  transition: border-color 0.15s ease, color 0.15s ease, background 0.15s ease;
}
.doc-star-btn:hover {
  border-color: var(--vp-c-brand-1);
  color: var(--vp-c-brand-1);
}
.doc-star-btn.primary {
  background: #059669;
  border-color: #059669;
  color: #ffffff;
}
.doc-star-btn.primary:hover {
  background: #047857;
  border-color: #047857;
  color: #ffffff;
}
</style>
