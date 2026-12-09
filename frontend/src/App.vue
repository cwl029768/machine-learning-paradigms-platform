<template>
  <div class="app-shell">
    <AppHeader />
    <main class="app-main">
      <div class="container">
        <router-view />
      </div>
    </main>
    <footer class="app-footer">
      <div class="container footer-inner">
        <p>
          <span class="footer-brand">ML Paradigms Lab</span>
          <span class="footer-sep">/</span>
          机器学习三范式交互式演示平台
        </p>
        <p class="footer-meta">Vue 3 · FastAPI · scikit-learn · NumPy · CPU only</p>
      </div>
    </footer>
  </div>
</template>

<script setup>
import AppHeader from './components/common/AppHeader.vue'
</script>
