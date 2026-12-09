<template>
  <div class="page-stack">
    <PageHero
      eyebrow="PARADIGM 02 · UNSUPERVISED LEARNING"
      title="无监督学习：K-Means 聚类"
      description="不提供真实类别标签，仅根据四个特征的相似性发现簇结构。调整 K 值后，后端重新执行标准化、KMeans 和 PCA，并把 150 个样本投影到二维平面。"
    >
      <template #meta>
        <span class="pill dark">K-Means</span>
        <span class="pill dark">PCA · 2D</span>
        <span class="pill dark">Silhouette Score</span>
      </template>
    </PageHero>

    <el-alert
      v-if="infoError"
      type="warning"
      :closable="false"
      show-icon
      title="无监督信息加载失败，已使用默认 K 范围"
      :description="infoError"
    />

    <UnsupervisedTheory />

    <div class="content-grid sidebar">
      <SectionCard
        title="聚类控制"
        subtitle="调整 K，然后让后端重新训练 KMeans。"
        tag="K-MEANS"
      >
        <div v-loading="infoLoading && !info">
          <ClusterControl
            v-model="k"
            :k-min="kMin"
            :k-max="kMax"
            :loading="clusterLoading"
            :dirty="dirty"
            @run="runCluster"
          />
        </div>
      </SectionCard>

      <div class="page-stack">
        <SectionCard
          title="PCA 二维聚类"
          subtitle="每个点是一个 Iris 样本，颜色表示 KMeans 给出的簇编号。"
          tag="PCA 2D"
        >
          <el-alert
            v-if="clusterError"
            type="error"
            :closable="false"
            show-icon
            :title="clusterError"
            class="chart-error"
          />
          <div v-loading="clusterLoading" class="chart-area">
            <ClusterScatter
              v-if="result"
              :points="result.points"
              :centers="result.centers"
              :explained-variance="result.explained_variance_ratio"
              :k="result.k"
            />
            <EmptyState
              v-else
              title="等待聚类结果"
              description="点击左侧运行聚类，后端会返回每个样本的 PCA 坐标与聚类标签。"
            >
              <template #icon><DataAnalysis /></template>
            </EmptyState>
          </div>
        </SectionCard>

        <SectionCard
          v-if="result"
          title="本次聚类结果"
          subtitle="轮廓系数与 PCA 解释方差均由后端计算。"
          tag="RESULT"
        >
          <ClusterSummary :result="result" />
        </SectionCard>
      </div>
    </div>

    <SectionCard
      v-if="result"
      title="聚类中心"
      subtitle="中心已从标准化空间反变换回原始特征单位，便于解释。"
      tag="CENTERS"
    >
      <CenterTable
        :centers="result.centers"
        :feature-names="featureNames"
        :feature-labels="featureLabels"
      />
    </SectionCard>

    <section class="interpretation-note">
      <div class="note-icon"><el-icon><InfoFilled /></el-icon></div>
      <div>
        <h3>如何解读聚类结果</h3>
        <p>
          簇编号是算法随机产生的编号，并不等于真实鸢尾花类别；轮廓系数衡量的是簇内紧密度和簇间分离度，不是分类准确率。
          页面只使用四维特征进行训练，真实类别标签从未参与 KMeans、PCA 或轮廓系数计算。
        </p>
      </div>
    </section>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { getUnsupervisedInfo, clusterIris } from '../api/unsupervised'
import { useAsyncTask } from '../composables/useAsyncTask'
import PageHero from '../components/common/PageHero.vue'
import SectionCard from '../components/common/SectionCard.vue'
import EmptyState from '../components/common/EmptyState.vue'
import UnsupervisedTheory from '../components/unsupervised/UnsupervisedTheory.vue'
import ClusterControl from '../components/unsupervised/ClusterControl.vue'
import ClusterScatter from '../components/unsupervised/ClusterScatter.vue'
import ClusterSummary from '../components/unsupervised/ClusterSummary.vue'
import CenterTable from '../components/unsupervised/CenterTable.vue'

const info = ref(null)
const result = ref(null)
const k = ref(3)
const lastRunK = ref(null)

const {
  loading: infoLoading,
  error: infoError,
  run: runInfo,
} = useAsyncTask(getUnsupervisedInfo)

const {
  loading: clusterLoading,
  error: clusterError,
  run: runClusterTask,
} = useAsyncTask(clusterIris)

const kMin = computed(() => info.value?.k_min ?? 2)
const kMax = computed(() => info.value?.k_max ?? 8)
const dirty = computed(
  () => result.value !== null && Number(k.value) !== Number(lastRunK.value),
)
const featureNames = computed(() => info.value?.dataset?.feature_names ?? [])
const featureLabels = computed(() => info.value?.dataset?.feature_labels ?? [])

async function runCluster() {
  if (clusterLoading.value) return

  try {
    const data = await runClusterTask(Number(k.value))
    result.value = data
    lastRunK.value = Number(k.value)
  } catch {
    // 错误由 useAsyncTask 记录并在页面统一展示
  }
}

async function loadPage() {
  try {
    const data = await runInfo()
    info.value = data
    k.value = data.default_k
  } catch {
    // 允许使用默认 K 继续尝试聚类
  }

  await runCluster()
}

onMounted(loadPage)
</script>

<style scoped>
.chart-area {
  min-height: 420px;
}

.chart-error {
  margin-bottom: 14px;
}

.interpretation-note {
  display: flex;
  align-items: flex-start;
  gap: 13px;
  padding: 18px 20px;
  border: 1px solid rgba(8, 145, 178, 0.14);
  border-radius: var(--radius-lg);
  background:
    linear-gradient(120deg, rgba(236, 254, 255, 0.85), rgba(255, 255, 255, 0.95)),
    var(--surface);
}

.note-icon {
  display: grid;
  place-items: center;
  flex-shrink: 0;
  width: 31px;
  height: 31px;
  border-radius: 9px;
  color: var(--cyan);
  background: var(--cyan-soft);
}

.interpretation-note h3 {
  color: var(--ink-soft);
  font-size: 12px;
  font-weight: 800;
}

.interpretation-note p {
  max-width: 920px;
  margin-top: 5px;
  color: var(--muted);
  font-size: 11px;
  line-height: 1.75;
}

@media (max-width: 620px) {
  .chart-area {
    min-height: 340px;
  }
}
</style>
