<template>
  <div class="page-stack">
    <PageHero
      eyebrow="PARADIGM 03 · REINFORCEMENT LEARNING"
      title="强化学习：Q-Learning 网格寻路"
      description="智能体在 10×10 的 GridWorld 中反复试错，通过奖励信号学习从起点到终点的策略。调整训练轮数、学习率、折扣因子与探索率，然后让后端真正训练一次 Q 表。"
    >
      <template #meta>
        <span class="pill dark">10 × 10 GridWorld</span>
        <span class="pill dark">Q-Learning</span>
        <span class="pill dark">max 200 steps / episode</span>
      </template>
    </PageHero>

    <div v-if="environmentError" class="error-banner">
      <el-alert
        type="warning"
        :closable="false"
        show-icon
        title="GridWorld 环境加载失败"
        :description="environmentError"
      />
      <el-button size="small" @click="loadPage">重新加载</el-button>
    </div>

    <ReinforcementTheory />

    <div class="content-grid sidebar">
      <SectionCard
        title="训练控制"
        subtitle="参数会直接传给后端 Q-Learning。"
        tag="PARAMETERS"
      >
        <div v-loading="environmentLoading && !environment" class="control-wrap">
          <TrainingForm
            v-if="environment"
            v-model="form"
            :limits="limits"
            :loading="trainLoading"
            :has-result="Boolean(result)"
            @submit="handleTrain"
            @reset="resetForm"
          />
          <EmptyState
            v-else
            title="正在读取环境"
            description="GridWorld 环境就绪后即可设置训练参数。"
          >
            <template #icon><Grid /></template>
          </EmptyState>
        </div>
      </SectionCard>

      <SectionCard
        title="GridWorld 环境"
        subtitle="深色格为障碍物，S 为起点，G 为终点，蓝色圆点为智能体。"
        tag="ENVIRONMENT"
      >
        <div v-if="environment" class="env-meta">
          <span class="pill">起点 {{ formatCoordinate(environment.start) }}</span>
          <span class="pill">终点 {{ formatCoordinate(environment.goal) }}</span>
          <span class="pill">障碍 {{ environment.obstacles.length }}</span>
          <span class="pill">BFS 最短 {{ environment.shortest_path_length }} 步</span>
        </div>

        <el-alert
          v-if="trainError"
          type="error"
          :closable="false"
          show-icon
          :title="trainError"
          class="train-error"
        />

        <GridWorldBoard
          v-if="environment"
          :environment="environment"
          :path="path"
          :active-step="activeStep"
        />
        <EmptyState
          v-else
          title="环境尚未加载"
          description="请确认后端已启动，然后重新加载 GridWorld。"
        >
          <template #icon><Grid /></template>
        </EmptyState>

        <div v-if="result" class="playback-panel">
          <div class="playback-head">
            <span>路径回放</span>
            <span class="mono">{{ activeStep }} / {{ maxStep }} 步</span>
          </div>
          <div class="playback-controls">
            <el-button type="primary" plain size="small" @click="togglePlayback">
              <el-icon>
                <VideoPause v-if="isPlaying" />
                <VideoPlay v-else />
              </el-icon>
              {{ playbackLabel }}
            </el-button>
            <el-button text size="small" @click="resetPlayback">回到起点</el-button>
            <span class="playback-note">路径来自后端贪心策略</span>
          </div>
          <el-progress
            :percentage="progressPercent"
            :show-text="false"
            :stroke-width="5"
            color="#0891b2"
          />
        </div>
      </SectionCard>
    </div>

    <div v-if="result" class="result-grid">
      <SectionCard
        title="训练奖励曲线"
        subtitle="原始奖励较嘈杂，移动平均线用于观察整体趋势。"
        tag="REWARD CURVE"
      >
        <RewardChart :history="result.reward_history" />
      </SectionCard>

      <SectionCard
        title="训练结果"
        subtitle="成功率和路径均来自本次后端训练。"
        tag="EVALUATION"
      >
        <TrainingSummary :result="result" />
      </SectionCard>
    </div>

    <SectionCard v-else title="训练结果" tag="EVALUATION">
      <EmptyState
        title="还没有训练结果"
        description="设置参数并点击“开始训练”，后端会返回 1500 个 episode 的奖励曲线和最终路径。"
      >
        <template #icon><TrendCharts /></template>
      </EmptyState>
    </SectionCard>
  </div>
</template>

<script setup>
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import { getRLEnvironment, trainQLearning } from '../api/reinforcement'
import { useAsyncTask } from '../composables/useAsyncTask'
import { formatCoordinate } from '../utils/format'
import PageHero from '../components/common/PageHero.vue'
import SectionCard from '../components/common/SectionCard.vue'
import EmptyState from '../components/common/EmptyState.vue'
import ReinforcementTheory from '../components/reinforcement/ReinforcementTheory.vue'
import TrainingForm from '../components/reinforcement/TrainingForm.vue'
import GridWorldBoard from '../components/reinforcement/GridWorldBoard.vue'
import RewardChart from '../components/reinforcement/RewardChart.vue'
import TrainingSummary from '../components/reinforcement/TrainingSummary.vue'

const environment = ref(null)
const result = ref(null)
const activeStep = ref(0)
const isPlaying = ref(false)
let playbackTimer = null

const form = ref({
  episodes: 1500,
  alpha: 0.1,
  gamma: 0.95,
  epsilon: 0.2,
})

const {
  loading: environmentLoading,
  error: environmentError,
  run: runEnvironment,
} = useAsyncTask(getRLEnvironment)

const {
  loading: trainLoading,
  error: trainError,
  run: runTraining,
} = useAsyncTask(trainQLearning)

const limits = computed(
  () =>
    environment.value?.param_limits || {
      episodes: [100, 3000],
      alpha: [0.01, 1],
      gamma: [0.5, 0.999],
      epsilon: [0, 1],
    },
)

const path = computed(() => result.value?.path || [])
const maxStep = computed(() => Math.max(0, path.value.length - 1))
const progressPercent = computed(() =>
  maxStep.value ? Math.round((activeStep.value / maxStep.value) * 100) : 0,
)
const playbackLabel = computed(() => {
  if (isPlaying.value) return '暂停回放'
  if (activeStep.value >= maxStep.value && maxStep.value > 0) return '从头回放'
  return '路径回放'
})

function stopPlayback() {
  isPlaying.value = false
  if (playbackTimer) {
    window.clearInterval(playbackTimer)
    playbackTimer = null
  }
}

function resetPlayback() {
  stopPlayback()
  activeStep.value = 0
}

function togglePlayback() {
  if (!path.value.length) return

  if (isPlaying.value) {
    stopPlayback()
    return
  }

  if (activeStep.value >= maxStep.value) {
    activeStep.value = 0
  }

  isPlaying.value = true
  playbackTimer = window.setInterval(() => {
    if (activeStep.value >= maxStep.value) {
      stopPlayback()
      return
    }
    activeStep.value += 1
  }, 140)
}

async function loadPage() {
  try {
    const data = await runEnvironment()
    environment.value = data
    Object.assign(form.value, data.default_params)
  } catch {
    // 错误由 useAsyncTask 记录并在页面统一展示
  }
}

async function handleTrain() {
  if (trainLoading.value) return

  try {
    const data = await runTraining({ ...form.value })
    stopPlayback()
    result.value = data
    activeStep.value = 0
  } catch {
    // 错误由 useAsyncTask 记录并在页面统一展示
  }
}

function resetForm() {
  if (!environment.value) return
  Object.assign(form.value, environment.value.default_params)
}

onMounted(loadPage)
onBeforeUnmount(stopPlayback)
</script>

<style scoped>
.error-banner {
  display: flex;
  align-items: center;
  gap: 12px;
}

.error-banner :deep(.el-alert) {
  flex: 1;
}

.control-wrap {
  min-height: 280px;
}

.env-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 12px;
}

.train-error {
  margin-bottom: 12px;
}

.playback-panel {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-top: 14px;
  padding: 11px 12px;
  border: 1px solid var(--line);
  border-radius: var(--radius-sm);
  background: var(--surface-muted);
}

.playback-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  color: var(--ink-soft);
  font-size: 10px;
  font-weight: 750;
}

.playback-head .mono {
  color: var(--muted-light);
  font-size: 9px;
  font-weight: 500;
}

.playback-controls {
  display: flex;
  align-items: center;
  gap: 7px;
}

.playback-note {
  margin-left: auto;
  color: var(--muted-light);
  font-size: 9px;
}

.result-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.1fr) minmax(0, 0.9fr);
  gap: 22px;
  align-items: start;
}

@media (max-width: 1080px) {
  .result-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 520px) {
  .playback-controls {
    flex-wrap: wrap;
  }

  .playback-note {
    flex-basis: 100%;
    margin-left: 0;
  }
}
</style>
