<template>
  <div class="page-stack">
    <PageHero
      eyebrow="PARADIGM 01 · SUPERVISED LEARNING"
      title="监督学习：Iris 鸢尾花分类"
      description="输入四个花朵测量特征，由后端训练好的 Logistic Regression 返回预测类别与三类概率。页面同时展示真实测试集上的准确率、F1 和混淆矩阵。"
    >
      <template #meta>
        <span class="pill dark">Logistic Regression</span>
        <span class="pill dark">Iris · 3 classes</span>
        <span class="pill dark">StandardScaler Pipeline</span>
      </template>
    </PageHero>

    <div v-if="metricsError" class="error-banner">
      <el-alert
        type="warning"
        :closable="false"
        show-icon
        title="模型指标加载失败"
        :description="metricsError"
      />
      <el-button size="small" @click="loadMetrics">重新加载</el-button>
    </div>

    <SupervisedTheory />

    <div class="content-grid two-col">
      <SectionCard
        title="输入鸢尾花特征"
        subtitle="四个特征均来自 Iris 数据集，单位为厘米。"
        tag="4 FEATURES"
      >
        <PredictionForm
          v-model="form"
          :presets="metrics?.sample_presets || []"
          :ranges="metrics?.feature_ranges || []"
          :loading="predictLoading"
          @submit="handlePredict"
        />
      </SectionCard>

      <SectionCard
        title="预测结果"
        subtitle="结果完全来自后端 /api/supervised/predict。"
        tag="BACKEND INFERENCE"
      >
        <div v-loading="predictLoading" class="prediction-panel">
          <el-alert
            v-if="predictError"
            type="error"
            :closable="false"
            show-icon
            :title="predictError"
          />

          <template v-if="prediction">
            <div class="prediction-spotlight">
              <div>
                <p class="result-label">预测类别</p>
                <p class="result-class">
                  <span
                    class="class-dot"
                    :style="{ background: classColor(prediction.predicted_label) }"
                  />
                  {{ prediction.predicted_label }}
                </p>
              </div>
              <div class="confidence-block">
                <p class="result-label">置信度</p>
                <p class="confidence-value mono">
                  {{ formatPercent(prediction.confidence) }}
                </p>
              </div>
            </div>

            <div class="probability-heading">
              <span>三类概率</span>
              <span class="probability-note mono">predict_proba</span>
            </div>
            <ProbabilityChart :probabilities="prediction.probabilities" />
          </template>

          <EmptyState
            v-else
            title="等待一次预测"
            description="填好四个特征后点击“预测类别”，这里会显示后端返回的类别、置信度和概率分布。"
          >
            <template #icon><Aim /></template>
          </EmptyState>
        </div>
      </SectionCard>
    </div>

    <SectionCard
      v-if="metrics"
      title="模型评价"
      subtitle="指标来自 30 条真实留出测试集；模型在 FastAPI 启动时训练一次并缓存。"
      tag="TEST SET"
    >
      <MetricsPanel
        :metrics="metrics.metrics"
        :model="metrics.model"
        :split="metrics.split"
      />

      <div class="evaluation-grid">
        <div class="confusion-panel">
          <ConfusionMatrix
            :matrix="metrics.metrics.confusion_matrix"
            :class-names="metrics.dataset.class_names"
          />
        </div>

        <div class="per-class-panel">
          <div class="per-class-head">
            <span>每类指标</span>
            <span class="mono">support = 10</span>
          </div>
          <el-table :data="metrics.metrics.per_class" size="small" class="class-table">
            <el-table-column prop="label" label="类别" min-width="96">
              <template #default="{ row }">
                <span class="class-name">
                  <i :style="{ background: classColor(row.label) }" />
                  {{ row.label }}
                </span>
              </template>
            </el-table-column>
            <el-table-column label="Precision" min-width="84">
              <template #default="{ row }">{{ formatPercent(row.precision) }}</template>
            </el-table-column>
            <el-table-column label="Recall" min-width="76">
              <template #default="{ row }">{{ formatPercent(row.recall) }}</template>
            </el-table-column>
            <el-table-column label="F1" min-width="70">
              <template #default="{ row }">{{ formatPercent(row.f1) }}</template>
            </el-table-column>
          </el-table>
        </div>
      </div>
    </SectionCard>

    <SectionCard v-else title="模型评价" tag="TEST SET">
      <div v-loading="metricsLoading" class="metrics-placeholder">
        <el-skeleton v-if="metricsLoading" :rows="4" animated />
        <EmptyState
          v-else
          title="指标暂不可用"
          description="请确认 FastAPI 后端已启动，再重新加载模型指标。"
        >
          <template #action>
            <el-button size="small" @click="loadMetrics">重新加载</el-button>
          </template>
        </EmptyState>
      </div>
    </SectionCard>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { getSupervisedMetrics, predictIris } from '../api/supervised'
import { useAsyncTask } from '../composables/useAsyncTask'
import { formatPercent } from '../utils/format'
import PageHero from '../components/common/PageHero.vue'
import SectionCard from '../components/common/SectionCard.vue'
import EmptyState from '../components/common/EmptyState.vue'
import SupervisedTheory from '../components/supervised/SupervisedTheory.vue'
import PredictionForm from '../components/supervised/PredictionForm.vue'
import ProbabilityChart from '../components/supervised/ProbabilityChart.vue'
import MetricsPanel from '../components/supervised/MetricsPanel.vue'
import ConfusionMatrix from '../components/supervised/ConfusionMatrix.vue'

const metrics = ref(null)
const prediction = ref(null)
const form = ref({
  sepal_length: 5.1,
  sepal_width: 3.5,
  petal_length: 1.4,
  petal_width: 0.2,
})

const {
  loading: metricsLoading,
  error: metricsError,
  run: runMetrics,
} = useAsyncTask(getSupervisedMetrics)

const {
  loading: predictLoading,
  error: predictError,
  run: runPredict,
} = useAsyncTask(predictIris)

async function loadMetrics() {
  try {
    const data = await runMetrics()
    metrics.value = data
    if (data?.sample_presets?.length) {
      Object.assign(form.value, data.sample_presets[0].features)
    }
  } catch {
    // 错误由 useAsyncTask 记录并在页面统一展示
  }
}

async function handlePredict() {
  if (predictLoading.value) return
  try {
    prediction.value = await runPredict({ ...form.value })
  } catch {
    // 错误由 useAsyncTask 记录并在页面统一展示
  }
}

function classColor(label) {
  return (
    {
      setosa: '#2563eb',
      versicolor: '#0891b2',
      virginica: '#7c3aed',
    }[label] || '#2563eb'
  )
}

onMounted(loadMetrics)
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

.prediction-panel {
  display: flex;
  flex-direction: column;
  gap: 16px;
  min-height: 300px;
}

.prediction-spotlight {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
  padding: 17px 18px;
  border: 1px solid rgba(37, 99, 235, 0.12);
  border-radius: var(--radius-md);
  background:
    radial-gradient(260px 120px at 100% 0%, rgba(8, 145, 178, 0.09), transparent 65%),
    var(--primary-soft);
}

.result-label {
  color: var(--muted);
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 0.03em;
}

.result-class {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-top: 5px;
  color: var(--ink);
  font-family: var(--font-mono);
  font-size: 24px;
  font-weight: 800;
  letter-spacing: -0.04em;
}

.class-dot {
  width: 9px;
  height: 9px;
  border-radius: 50%;
  box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.08);
}

.confidence-block {
  text-align: right;
}

.confidence-value {
  margin-top: 4px;
  color: var(--primary-dark);
  font-size: 19px;
  font-weight: 800;
}

.probability-heading {
  display: flex;
  align-items: center;
  justify-content: space-between;
  color: var(--ink-soft);
  font-size: 11px;
  font-weight: 750;
}

.probability-note {
  color: var(--muted-light);
  font-size: 9px;
  font-weight: 500;
}

.evaluation-grid {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
  gap: 24px;
  margin-top: 22px;
}

.confusion-panel {
  min-width: 0;
}

.per-class-panel {
  min-width: 0;
}

.per-class-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 12px;
  color: var(--ink);
  font-size: 13px;
  font-weight: 800;
}

.per-class-head .mono {
  color: var(--muted-light);
  font-size: 9px;
  font-weight: 500;
}

.class-name {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  color: var(--ink-soft);
  font-weight: 650;
}

.class-name i {
  display: inline-block;
  width: 6px;
  height: 6px;
  border-radius: 50%;
}

.class-table {
  border: 1px solid var(--line);
  border-radius: var(--radius-sm);
}

.metrics-placeholder {
  min-height: 150px;
}

@media (max-width: 860px) {
  .evaluation-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 460px) {
  .prediction-spotlight {
    align-items: flex-start;
    flex-direction: column;
  }

  .confidence-block {
    text-align: left;
  }
}
</style>
