<script setup lang="ts">
const repoUrl = 'https://github.com/rodson/learn-economics'
const discussionsUrl = 'https://github.com/rodson/learn-economics/discussions'
const releasesUrl = 'https://github.com/rodson/learn-economics/releases'
</script>

<template>
  <div class="doc-star-banner">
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
</template>

<style scoped>
.doc-star-banner {
  margin-top: 36px;
  padding: 18px 20px;
  border-radius: 12px;
  border: 1px solid var(--vp-c-divider);
  background: var(--vp-c-bg-soft);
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
  background: var(--vp-c-brand-1);
  border-color: var(--vp-c-brand-1);
  color: #ffffff;
}
.doc-star-btn.primary:hover {
  background: var(--vp-c-brand-2);
  border-color: var(--vp-c-brand-2);
  color: #ffffff;
}
</style>
