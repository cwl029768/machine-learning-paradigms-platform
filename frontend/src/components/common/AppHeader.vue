<template>
  <header class="site-header">
    <div class="container header-inner">
      <RouterLink class="brand" to="/" aria-label="返回首页">
        <span class="brand-mark">ML</span>
        <span class="brand-copy">
          <strong>ML Paradigms</strong>
          <small>三范式交互实验室</small>
        </span>
      </RouterLink>

      <nav class="main-nav" aria-label="主导航">
        <RouterLink
          to="/"
          class="nav-link"
          :class="{ 'is-active': route.path === '/' }"
        >
          首页
        </RouterLink>
        <RouterLink to="/supervised" class="nav-link" active-class="is-active">
          监督学习
        </RouterLink>
        <RouterLink to="/unsupervised" class="nav-link" active-class="is-active">
          无监督学习
        </RouterLink>
        <RouterLink to="/reinforcement" class="nav-link" active-class="is-active">
          强化学习
        </RouterLink>
      </nav>

      <div
        class="api-status"
        :class="`is-${healthState}`"
        :title="healthMessage"
        aria-live="polite"
      >
        <span class="status-dot" />
        <span>{{ statusText }}</span>
      </div>
    </div>
  </header>
</template>

<script setup>
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import { getHealth } from '../../api/health'

const route = useRoute()
const healthState = ref('checking')
const healthMessage = ref('正在检查后端服务')
let timer = null

const statusText = computed(() => {
  if (healthState.value === 'online') return 'API 在线'
  if (healthState.value === 'offline') return 'API 离线'
  return '检测中'
})

async function checkHealth() {
  try {
    const data = await getHealth()
    healthState.value = data?.supervised_model_ready ? 'online' : 'checking'
    healthMessage.value = data?.supervised_model_ready
      ? 'FastAPI 与模型服务正常'
      : '后端已启动，模型仍在初始化'
  } catch (error) {
    healthState.value = 'offline'
    healthMessage.value = error?.message || '无法连接后端服务'
  }
}

function markOnline() {
  healthState.value = 'online'
  healthMessage.value = 'FastAPI 与模型服务正常'
}

function markOffline() {
  healthState.value = 'offline'
  healthMessage.value = '无法连接后端服务'
}

onMounted(() => {
  checkHealth()
  timer = window.setInterval(checkHealth, 30000)
  window.addEventListener('ml-api-online', markOnline)
  window.addEventListener('ml-api-offline', markOffline)
})

onBeforeUnmount(() => {
  if (timer) window.clearInterval(timer)
  window.removeEventListener('ml-api-online', markOnline)
  window.removeEventListener('ml-api-offline', markOffline)
})
</script>

<style scoped>
.site-header {
  position: sticky;
  top: 0;
  z-index: 30;
  border-bottom: 1px solid rgba(148, 163, 184, 0.14);
  background: rgba(11, 18, 32, 0.94);
  backdrop-filter: blur(16px);
}

.header-inner {
  display: flex;
  align-items: center;
  min-height: 72px;
  gap: 28px;
}

.brand {
  display: inline-flex;
  align-items: center;
  gap: 11px;
  flex-shrink: 0;
}

.brand-mark {
  display: grid;
  place-items: center;
  width: 38px;
  height: 38px;
  border: 1px solid rgba(125, 211, 252, 0.28);
  border-radius: 12px;
  color: #e0f2fe;
  background:
    linear-gradient(135deg, rgba(56, 189, 248, 0.28), rgba(99, 102, 241, 0.4)),
    rgba(148, 163, 184, 0.1);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.18);
  font-family: var(--font-mono);
  font-size: 13px;
  font-weight: 800;
  letter-spacing: 0.02em;
}

.brand-copy {
  display: flex;
  flex-direction: column;
  gap: 1px;
  color: #f8fafc;
}

.brand-copy strong {
  font-size: 14px;
  font-weight: 800;
  letter-spacing: 0.02em;
}

.brand-copy small {
  color: #94a3b8;
  font-size: 11px;
  letter-spacing: 0.06em;
}

.main-nav {
  display: flex;
  align-items: center;
  gap: 5px;
  min-width: 0;
  flex: 1;
}

.nav-link {
  padding: 8px 13px;
  border: 1px solid transparent;
  border-radius: 9px;
  color: #aebbd0;
  font-size: 13px;
  font-weight: 600;
  white-space: nowrap;
  transition:
    color 150ms ease,
    background-color 150ms ease,
    border-color 150ms ease;
}

.nav-link:hover {
  color: #f8fafc;
  background: rgba(148, 163, 184, 0.1);
}

.nav-link.is-active {
  color: #e0f2fe;
  border-color: rgba(125, 211, 252, 0.2);
  background: rgba(56, 189, 248, 0.12);
}

.api-status {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  flex-shrink: 0;
  padding: 6px 10px;
  border: 1px solid rgba(148, 163, 184, 0.18);
  border-radius: 999px;
  color: #cbd5e1;
  background: rgba(148, 163, 184, 0.08);
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.02em;
}

.status-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: #94a3b8;
}

.api-status.is-online .status-dot {
  background: #34d399;
  box-shadow: 0 0 0 4px rgba(52, 211, 153, 0.12);
}

.api-status.is-offline .status-dot {
  background: #f87171;
  box-shadow: 0 0 0 4px rgba(248, 113, 113, 0.12);
}

.api-status.is-online {
  color: #a7f3d0;
}

.api-status.is-offline {
  color: #fecaca;
}

@media (max-width: 820px) {
  .header-inner {
    gap: 16px;
    min-height: 66px;
  }

  .brand-copy small {
    display: none;
  }

  .main-nav {
    overflow-x: auto;
    scrollbar-width: none;
  }

  .main-nav::-webkit-scrollbar {
    display: none;
  }

  .nav-link {
    padding: 7px 9px;
    font-size: 12px;
  }
}

@media (max-width: 640px) {
  .header-inner {
    flex-wrap: wrap;
    padding-top: 10px;
    padding-bottom: 10px;
  }

  .brand {
    flex: 1;
  }

  .api-status {
    order: 2;
  }

  .main-nav {
    order: 3;
    flex-basis: 100%;
    padding-bottom: 2px;
  }
}
</style>
