<template>
  <div class="not-found">
    <p class="code mono">404</p>
    <h1>页面不存在</h1>
    <p>你访问的页面可能已经移动，或者地址输入有误。</p>
    <RouterLink to="/" class="btn primary">返回首页</RouterLink>
  </div>
</template>

<style scoped>
.not-found {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-height: 52vh;
  padding: 40px 20px;
  text-align: center;
}

.code {
  color: var(--primary);
  font-size: 44px;
  font-weight: 800;
  letter-spacing: -0.08em;
}

h1 {
  margin-top: 7px;
  color: var(--ink);
  font-size: 24px;
  font-weight: 800;
}

p:not(.code) {
  margin-top: 8px;
  color: var(--muted);
  font-size: 12px;
}

.btn {
  margin-top: 20px;
}
</style>
