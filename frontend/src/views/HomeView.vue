<template>
  <div class="page-stack home-page">
    <PageHero
      eyebrow="MACHINE LEARNING · INTERACTIVE LAB"
      title="机器学习三范式交互式演示平台"
      description="从算法原理、可调参数到真实运行，三个机器学习模型把课堂概念变成可操作的实验：既能看公式和图示，也能亲手训练并观察结果。"
      size="large"
    >
      <template #meta>
        <span class="pill dark"><i class="meta-dot" /> 真实模型运行</span>
        <span class="pill dark">CPU 可复现</span>
        <span class="pill dark">Vue 3 + FastAPI</span>
      </template>
      <template #actions>
        <RouterLink to="/supervised" class="btn light">
          开始探索
          <el-icon><ArrowRight /></el-icon>
        </RouterLink>
        <a href="#paradigms" class="btn outline-light">查看三种范式</a>
      </template>
    </PageHero>

    <section class="home-stats" aria-label="平台概览">
      <div v-for="stat in stats" :key="stat.label" class="stat-item">
        <span class="stat-value mono">{{ stat.value }}</span>
        <span class="stat-label">{{ stat.label }}</span>
        <span class="stat-note">{{ stat.note }}</span>
      </div>
    </section>

    <section id="paradigms" class="paradigm-section">
      <div class="section-heading">
        <div>
          <p class="section-kicker">THREE PARADIGMS</p>
          <h2>三个模型，三种学习方式</h2>
        </div>
        <p class="section-copy">
          每个模块都有独立页面、算法原理区和真实后端接口。先理解原理，再调整参数，观察模型如何变化。
        </p>
      </div>

      <div class="paradigm-grid">
        <RouterLink
          v-for="item in paradigms"
          :key="item.id"
          :to="item.path"
          class="paradigm-card"
          :class="`accent-${item.accent}`"
        >
          <div class="card-topline">
            <span class="card-index mono">{{ item.index }}</span>
            <span class="card-icon">
              <component :is="item.icon" />
            </span>
          </div>
          <p class="card-eyebrow">{{ item.english }}</p>
          <h3>{{ item.title }}</h3>
          <p class="card-description">{{ item.description }}</p>

          <div class="algorithm-row">
            <span class="algorithm-label">算法</span>
            <span class="algorithm-name">{{ item.algorithm }}</span>
          </div>

          <ul class="feature-list">
            <li v-for="feature in item.features" :key="feature">
              <span class="feature-check">✓</span>
              {{ feature }}
            </li>
          </ul>

          <span class="card-link">
            进入模块
            <el-icon><ArrowRight /></el-icon>
          </span>
        </RouterLink>
      </div>
    </section>

    <section class="flow-panel">
      <div class="flow-heading">
        <p class="section-kicker">HOW IT WORKS</p>
        <h2>从参数到结果，三步完成一次实验</h2>
      </div>
      <div class="flow-steps">
        <div v-for="(step, index) in flow" :key="step.title" class="flow-step">
          <span class="flow-number mono">0{{ index + 1 }}</span>
          <div>
            <h3>{{ step.title }}</h3>
            <p>{{ step.description }}</p>
          </div>
        </div>
      </div>
    </section>

    <section class="stack-panel">
      <div>
        <p class="section-kicker">TECH STACK</p>
        <h2>轻量、清晰、可现场演示</h2>
        <p class="stack-copy">
          前端负责交互和可视化，后端负责真实训练与推理。所有模型都在普通 CPU 上运行。
        </p>
      </div>
      <div class="stack-chips">
        <span v-for="tech in stack" :key="tech">{{ tech }}</span>
      </div>
    </section>
  </div>
</template>

<script setup>
import { markRaw } from 'vue'
import { Aim, ArrowRight, Cpu, DataAnalysis } from '@element-plus/icons-vue'
import PageHero from '../components/common/PageHero.vue'

const stats = [
  { value: '03', label: '模型范式', note: '监督 / 无监督 / 强化' },
  { value: '07', label: '后端接口', note: '真实 FastAPI 请求' },
  { value: '100%', label: 'CPU 运行', note: '无需 GPU' },
]

const paradigms = [
  {
    id: 'supervised',
    index: '01',
    title: '监督学习',
    english: 'SUPERVISED LEARNING',
    algorithm: 'Logistic Regression',
    accent: 'blue',
    icon: markRaw(Cpu),
    path: '/supervised',
    description: '用带标签的鸢尾花数据训练分类器，输入四个特征，得到预测类别与三类概率。',
    features: ['Iris 鸢尾花三分类', '真实测试集指标与混淆矩阵', '逻辑回归概率输出'],
  },
  {
    id: 'unsupervised',
    index: '02',
    title: '无监督学习',
    english: 'UNSUPERVISED LEARNING',
    algorithm: 'K-Means + PCA',
    accent: 'cyan',
    icon: markRaw(DataAnalysis),
    path: '/unsupervised',
    description: '不提供真实类别标签，只根据四个特征的相似性发现簇结构，并用 PCA 投影到二维。',
    features: ['自由调整聚类数量 K', 'PCA 二维散点图', '轮廓系数与聚类中心'],
  },
  {
    id: 'reinforcement',
    index: '03',
    title: '强化学习',
    english: 'REINFORCEMENT LEARNING',
    algorithm: 'Q-Learning',
    accent: 'violet',
    icon: markRaw(Aim),
    path: '/reinforcement',
    description: '让智能体在带障碍物的 10×10 网格中反复试错，学习一条从起点到终点的路径。',
    features: ['可调训练轮数与探索率', '奖励曲线与最终路径', '训练成功率与最短路径对比'],
  },
]

const flow = [
  {
    title: '选择范式',
    description: '从三个独立模块进入对应的机器学习任务。',
  },
  {
    title: '调整参数',
    description: '输入特征、调整 K 值，或配置强化学习训练参数。',
  },
  {
    title: '查看结果',
    description: '后端实时运行模型，页面展示真实指标、图表和路径。',
  },
]

const stack = [
  'Vue 3',
  'Vite',
  'Element Plus',
  'ECharts',
  'Axios',
  'FastAPI',
  'scikit-learn',
  'NumPy',
  'Pandas',
]
</script>

<style scoped>
.home-page {
  gap: 28px;
}

.meta-dot {
  display: inline-block;
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: #34d399;
  box-shadow: 0 0 0 3px rgba(52, 211, 153, 0.12);
}

.home-stats {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 1px;
  overflow: hidden;
  border: 1px solid var(--line);
  border-radius: var(--radius-md);
  background: var(--line);
  box-shadow: var(--shadow-sm);
}

.stat-item {
  display: grid;
  grid-template-columns: auto 1fr;
  align-items: baseline;
  column-gap: 8px;
  padding: 17px 20px;
  background: var(--surface);
}

.stat-value {
  color: var(--ink);
  font-size: 25px;
  font-weight: 800;
  letter-spacing: -0.05em;
}

.stat-label {
  color: var(--ink-soft);
  font-size: 11px;
  font-weight: 700;
}

.stat-note {
  grid-column: 2;
  margin-top: 2px;
  color: var(--muted-light);
  font-size: 10px;
}

.paradigm-section {
  padding-top: 4px;
}

.section-heading {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 26px;
  margin-bottom: 18px;
}

.section-kicker {
  margin-bottom: 6px;
  color: var(--primary);
  font-family: var(--font-mono);
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 0.12em;
}

h2 {
  color: var(--ink);
  font-size: clamp(20px, 2.2vw, 26px);
  font-weight: 800;
  letter-spacing: -0.025em;
}

.section-copy {
  max-width: 400px;
  color: var(--muted);
  font-size: 12px;
  line-height: 1.75;
}

.paradigm-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 16px;
}

.paradigm-card {
  position: relative;
  display: flex;
  flex-direction: column;
  min-height: 360px;
  padding: 20px;
  overflow: hidden;
  border: 1px solid var(--line);
  border-radius: var(--radius-lg);
  background: var(--surface);
  box-shadow: var(--shadow-sm);
  transition:
    transform 180ms ease,
    border-color 180ms ease,
    box-shadow 180ms ease;
}

.paradigm-card::after {
  content: '';
  position: absolute;
  top: 0;
  left: 20px;
  right: 20px;
  height: 2px;
  border-radius: 0 0 999px 999px;
  background: var(--primary);
  opacity: 0.72;
}

.paradigm-card:hover {
  transform: translateY(-3px);
  border-color: rgba(37, 99, 235, 0.22);
  box-shadow: var(--shadow-md);
}

.paradigm-card.accent-cyan::after {
  background: var(--cyan);
}

.paradigm-card.accent-violet::after {
  background: var(--violet);
}

.card-topline {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 24px;
}

.card-index {
  color: var(--muted-light);
  font-size: 10px;
  letter-spacing: 0.08em;
}

.card-icon {
  display: grid;
  place-items: center;
  width: 38px;
  height: 38px;
  border: 1px solid rgba(37, 99, 235, 0.12);
  border-radius: 11px;
  color: var(--primary);
  background: var(--primary-soft);
  font-size: 18px;
}

.accent-cyan .card-icon {
  color: var(--cyan);
  border-color: rgba(8, 145, 178, 0.12);
  background: var(--cyan-soft);
}

.accent-violet .card-icon {
  color: var(--violet);
  border-color: rgba(124, 58, 237, 0.12);
  background: var(--violet-soft);
}

.card-eyebrow {
  margin-bottom: 4px;
  color: var(--muted-light);
  font-family: var(--font-mono);
  font-size: 8px;
  font-weight: 600;
  letter-spacing: 0.07em;
}

.paradigm-card h3 {
  color: var(--ink);
  font-size: 21px;
  font-weight: 800;
  letter-spacing: -0.02em;
}

.card-description {
  min-height: 54px;
  margin-top: 9px;
  color: var(--muted);
  font-size: 12px;
  line-height: 1.7;
}

.algorithm-row {
  display: flex;
  align-items: center;
  gap: 7px;
  margin-top: 14px;
  padding: 7px 8px;
  border-radius: 7px;
  background: var(--surface-muted);
}

.algorithm-label {
  color: var(--muted-light);
  font-family: var(--font-mono);
  font-size: 8px;
}

.algorithm-name {
  color: var(--ink-soft);
  font-family: var(--font-mono);
  font-size: 10px;
  font-weight: 700;
}

.feature-list {
  display: flex;
  flex-direction: column;
  gap: 6px;
  margin: 13px 0 17px;
  padding: 0;
  list-style: none;
}

.feature-list li {
  display: flex;
  align-items: center;
  gap: 7px;
  color: var(--muted);
  font-size: 10px;
  line-height: 1.5;
}

.feature-check {
  color: var(--success);
  font-size: 10px;
  font-weight: 800;
}

.card-link {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  margin-top: auto;
  color: var(--primary);
  font-size: 11px;
  font-weight: 750;
}

.accent-cyan .card-link {
  color: var(--cyan);
}

.accent-violet .card-link {
  color: var(--violet);
}

.flow-panel {
  display: grid;
  grid-template-columns: 0.75fr 1.25fr;
  gap: 28px;
  padding: 26px 28px;
  border: 1px solid var(--line);
  border-radius: var(--radius-lg);
  background:
    linear-gradient(110deg, rgba(239, 246, 255, 0.82), rgba(255, 255, 255, 0.96)),
    var(--surface);
  box-shadow: var(--shadow-sm);
}

.flow-steps {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 14px;
}

.flow-step {
  display: flex;
  gap: 10px;
  padding: 11px;
  border: 1px solid var(--line);
  border-radius: var(--radius-sm);
  background: rgba(255, 255, 255, 0.74);
}

.flow-number {
  color: var(--primary);
  font-size: 10px;
  font-weight: 800;
}

.flow-step h3 {
  color: var(--ink-soft);
  font-size: 11px;
  font-weight: 750;
}

.flow-step p {
  margin-top: 4px;
  color: var(--muted);
  font-size: 10px;
  line-height: 1.6;
}

.stack-panel {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 28px;
  padding: 22px 25px;
  border: 1px solid var(--line);
  border-radius: var(--radius-lg);
  background: var(--surface);
}

.stack-copy {
  max-width: 550px;
  margin-top: 6px;
  color: var(--muted);
  font-size: 11px;
  line-height: 1.7;
}

.stack-chips {
  display: flex;
  flex-wrap: wrap;
  justify-content: flex-end;
  gap: 6px;
}

.stack-chips span {
  padding: 5px 8px;
  border: 1px solid var(--line);
  border-radius: 6px;
  color: var(--muted);
  background: var(--surface-muted);
  font-family: var(--font-mono);
  font-size: 9px;
}

@media (max-width: 980px) {
  .paradigm-grid {
    grid-template-columns: 1fr;
  }

  .paradigm-card {
    min-height: auto;
  }

  .card-description {
    min-height: auto;
  }

  .feature-list {
    margin-bottom: 15px;
  }

  .flow-panel {
    grid-template-columns: 1fr;
  }

  .stack-panel {
    align-items: flex-start;
    flex-direction: column;
  }

  .stack-chips {
    justify-content: flex-start;
  }
}

@media (max-width: 700px) {
  .home-stats {
    grid-template-columns: 1fr;
    gap: 1px;
  }

  .stat-item {
    grid-template-columns: auto 1fr;
  }

  .section-heading {
    align-items: flex-start;
    flex-direction: column;
    gap: 8px;
  }

  .flow-steps {
    grid-template-columns: 1fr;
  }
}
</style>
