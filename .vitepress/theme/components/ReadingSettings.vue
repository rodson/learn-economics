<script setup lang="ts">
import { onMounted, ref } from 'vue'

const STORAGE_KEY = 'vle-reading-size'
const labels = ['小', '标准', '大']
const size = ref(1)

const apply = (level: number) => {
  size.value = level
  document.documentElement.dataset.readingSize = String(level)
  try {
    localStorage.setItem(STORAGE_KEY, String(level))
  } catch {
    /* 无痕模式下忽略存储错误，本页仍生效 */
  }
}

onMounted(() => {
  try {
    const saved = localStorage.getItem(STORAGE_KEY)
    const level = saved === null ? 1 : Number(saved)
    apply(Number.isInteger(level) && level >= 0 && level <= 2 ? level : 1)
  } catch {
    apply(1)
  }
})
</script>

<template>
  <div class="reading-size" role="group" aria-label="正文字号">
    <span class="reading-size-label">字号</span>
    <div class="reading-size-track">
      <button
        v-for="(label, index) in labels"
        :key="label"
        type="button"
        class="reading-size-option"
        :class="{ active: size === index }"
        :aria-pressed="size === index"
        :aria-label="`正文字号：${label}`"
        :title="label"
        @click="apply(index)"
      >
        {{ label }}
      </button>
    </div>
  </div>
</template>

<style scoped>
.reading-size {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  margin: 0 0 22px;
  padding: 0 0 18px;
  border-bottom: 1px solid var(--vp-c-divider);
}

.reading-size-label {
  font-size: 11px;
  letter-spacing: 0.16em;
  color: var(--vp-c-text-3);
  white-space: nowrap;
}

.reading-size-track {
  display: flex;
  gap: 2px;
  padding: 2px;
  border: 1px solid var(--vp-c-divider);
  border-radius: 999px;
  background: var(--vp-c-bg-soft);
}

.reading-size-option {
  min-width: 34px;
  padding: 4px 8px;
  border: 0;
  border-radius: 999px;
  background: transparent;
  color: var(--vp-c-text-2);
  font-family: inherit;
  font-size: 11px;
  line-height: 1.4;
  cursor: pointer;
  transition: color var(--vle-motion), background-color var(--vle-motion);
}

.reading-size-option:hover {
  color: var(--vp-c-text-1);
  background: var(--vp-c-bg-elv);
}

.reading-size-option.active {
  background: var(--vp-c-bg-elv);
  color: var(--vp-c-brand-1);
  font-weight: 600;
  box-shadow: var(--vle-shadow-1);
}

.dark .reading-size-track {
  border-color: #3c3b35;
  background: #262620;
}

.dark .reading-size-option.active {
  background: #303029;
}
</style>
