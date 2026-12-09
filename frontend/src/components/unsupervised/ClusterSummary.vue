<template>
  <div class="cluster-summary">
    <div class="metric-grid three">
      <MetricCard
        label="轮廓系数"
        :value="formatNumber(result.silhouette_score, 4)"
        :hint="quality.hint"
        accent="cyan"
      />
      <MetricCard
        label="簇内平方和 Inertia"
        :value="formatNumber(result.inertia, 2)"
        hint="越小表示簇内越紧密"
        accent="violet"
      />
      <MetricCard
        label="PCA 解释方差"
        :value="formatPercent(explainedTotal)"
        hint="PC1 + PC2 覆盖的信息比例"
        accent="green"
      />
    </div>

    <div class="quality-note" :class="`quality-${quality.level}`">
      <div class="quality-head">
        <span class="quality-badge">{{ quality.label }}</span>
        <span class="quality-title">K = {{ result.k }} 的聚类质量</span>
      </div>
      <p>{{ quality.description }}</p>
    </div>

    <div class="cluster-bottom">
      <div>
        <p class="mini-title">簇大小</p>
        <div class="size-list">
          <span
            v-for="(size, index) in result.cluster_sizes"
            :key="index"
            class="size-chip"
          >
            <i :style="{ background: palette[index % palette.length] }" />
            C{{ index }} · {{ size }}
          </span>
        </div>
      </div>
      <div class="truth-note">
        <el-icon><CircleCheck /></el-icon>
        <span>仅使用四特征，未使用真实标签</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import MetricCard from '../common/MetricCard.vue'
import { chartPalette as palette } from '../../utils/chart'
import { formatNumber, formatPercent } from '../../utils/format'

const props = defineProps({
  result: {
    type: Object,
    required: true,
  },
})

const explainedTotal = computed(() =>
  (props.result.explained_variance_ratio || []).reduce(
    (sum, value) => sum + Number(value),
    0,
  ),
)

const quality = computed(() => {
  const score = Number(props.result.silhouette_score)
  if (score >= 0.5) {
    return {
      level: 'good',
      label: '结构清晰',
      hint: '越接近 1 越好',
      description:
        '轮廓系数较高，说明样本与所在簇的匹配程度较好，不同簇之间的分离也比较明显。可以把当前 K 作为演示结果的参考。',
    }
  }
  if (score >= 0.25) {
    return {
      level: 'medium',
      label: '结构中等',
      hint: '存在一定重叠',
      description:
        '轮廓系数处于中等水平，簇内仍有一定紧密度，但簇之间可能存在重叠。可以尝试调整 K 观察结构变化。',
    }
  }
  return {
    level: 'weak',
    label: '重叠较多',
    hint: '簇边界较模糊',
    description:
      '当前 K 下轮廓系数偏低，说明簇之间重叠较多。KMeans 假设簇近似球形，对非球形结构不一定最优。',
  }
})
</script>

<style scoped>
.cluster-summary {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.quality-note {
  padding: 12px 13px;
  border: 1px solid var(--line);
  border-radius: var(--radius-sm);
  background: var(--surface-muted);
}

.quality-head {
  display: flex;
  align-items: center;
  gap: 8px;
}

.quality-badge {
  padding: 3px 7px;
  border-radius: 999px;
  color: var(--primary);
  background: var(--primary-soft);
  font-size: 9px;
  font-weight: 800;
}

.quality-good .quality-badge {
  color: var(--success);
  background: var(--success-soft);
}

.quality-medium .quality-badge {
  color: var(--warning);
  background: var(--warning-soft);
}

.quality-title {
  color: var(--ink-soft);
  font-size: 11px;
  font-weight: 750;
}

.quality-note p {
  margin-top: 6px;
  color: var(--muted);
  font-size: 11px;
  line-height: 1.7;
}

.cluster-bottom {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 14px;
}

.mini-title {
  margin-bottom: 6px;
  color: var(--muted-light);
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.05em;
}

.size-list {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.size-chip {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 4px 7px;
  border: 1px solid var(--line);
  border-radius: 6px;
  color: var(--muted);
  background: var(--surface);
  font-family: var(--font-mono);
  font-size: 9px;
}

.size-chip i {
  width: 6px;
  height: 6px;
  border-radius: 50%;
}

.truth-note {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  color: var(--success);
  font-size: 10px;
  white-space: nowrap;
}

@media (max-width: 640px) {
  .cluster-bottom {
    align-items: flex-start;
    flex-direction: column;
  }
}
</style>
