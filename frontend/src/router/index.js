import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    name: 'home',
    component: () => import('../views/HomeView.vue'),
    meta: { title: '首页' },
  },
  {
    path: '/supervised',
    name: 'supervised',
    component: () => import('../views/SupervisedView.vue'),
    meta: { title: '监督学习' },
  },
  {
    path: '/unsupervised',
    name: 'unsupervised',
    component: () => import('../views/UnsupervisedView.vue'),
    meta: { title: '无监督学习' },
  },
  {
    path: '/reinforcement',
    name: 'reinforcement',
    component: () => import('../views/ReinforcementView.vue'),
    meta: { title: '强化学习' },
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'not-found',
    component: () => import('../views/NotFoundView.vue'),
    meta: { title: '页面不存在' },
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior: () => ({ top: 0 }),
})

router.afterEach((to) => {
  const page = to.meta?.title ? `${to.meta.title} · ` : ''
  document.title = `${page}机器学习三范式交互式演示平台`
})

export default router
