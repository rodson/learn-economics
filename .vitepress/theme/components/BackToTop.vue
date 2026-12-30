<script setup lang="ts">
import { onMounted, onUnmounted, ref } from 'vue'

const visible = ref(false)
let frame = 0

const measure = () => {
  frame = 0
  visible.value = window.scrollY > 600
}

const schedule = () => {
  if (!frame) frame = requestAnimationFrame(measure)
}

const toTop = () => {
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches
  window.scrollTo({ top: 0, behavior: reduced ? 'auto' : 'smooth' })
}

onMounted(() => {
  measure()
  window.addEventListener('scroll', schedule, { passive: true })
})

onUnmounted(() => {
  if (frame) cancelAnimationFrame(frame)
  window.removeEventListener('scroll', schedule)
})
</script>

<template>
  <Transition name="top-fade">
    <button v-show="visible" class="back-to-top" type="button" aria-label="返回顶部" @click="toTop">
      <svg viewBox="0 0 20 20" width="16" height="16" fill="none" aria-hidden="true">
        <path d="M10 16V4m0 0L4.5 9.5M10 4l5.5 5.5" stroke="currentColor" stroke-width="1.5"
          stroke-linecap="round" stroke-linejoin="round" />
      </svg>
    </button>
  </Transition>
</template>

<style scoped>
.back-to-top {
  position: fixed;
  right: 28px;
  bottom: 28px;
  z-index: 40;
  display: grid;
  place-items: center;
  width: 40px;
  height: 40px;
  padding: 0;
  border: 1px solid var(--vp-c-divider);
  border-radius: 50%;
  background: var(--vp-c-bg-elv);
  color: var(--vp-c-text-2);
  cursor: pointer;
  box-shadow: var(--vle-shadow-1);
  transition: color var(--vle-motion), border-color var(--vle-motion),
    background-color var(--vle-motion), transform var(--vle-motion), box-shadow var(--vle-motion);
}

.back-to-top:hover {
  color: var(--vp-c-brand-1);
  border-color: var(--vp-c-brand-1);
  background: var(--vp-c-brand-soft);
  transform: translateY(-2px);
  box-shadow: var(--vle-shadow-2);
}

.top-fade-enter-active,
.top-fade-leave-active {
  transition: opacity var(--vle-motion), transform var(--vle-motion);
}

.top-fade-enter-from,
.top-fade-leave-to {
  opacity: 0;
  transform: translateY(8px);
}

@media (max-width: 639px) {
  .back-to-top {
    right: 18px;
    bottom: 18px;
  }
}

@media print {
  .back-to-top {
    display: none !important;
  }
}
</style>
