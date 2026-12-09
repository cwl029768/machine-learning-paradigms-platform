<template>
  <div class="cluster-control">
    <div class="k-readout">
      <div>
        <p class="control-eyebrow">CLUSTER COUNT</p>
        <p class="k-value mono">K = {{ model }}</p>
      </div>
      <div class="k-readout-side">
        <el-input-number
          v-model="model"
          :min="kMin"
          :max="kMax"
          :step="1"
          size="small"
          class="k-input"
        />
        <span v-if="dirty" class="dirty-tag">参数已变化</span>
      </div>
    </div>

    <el-slider
      v-model="model"
      :min="kMin"
      :max="kMax"
      :step="1"
      :marks="marks"
      show-stops
      class="k-slider"
    />

    <div class="control-note">
      <p>K 表示希望把样本划分为多少个簇。</p>
      <p>K 增大时簇更细，轮廓系数用于衡量簇内紧密度与簇间分离度。</p>
    </div>

    <el-button
      type="primary"
      size="large"
      class="run-btn"
      :loading="loading"
      @click="$emit('run')"
    >
      <el-icon v-if="!loading"><Refresh /></el-icon>
      运行聚类
    </el-button>

    <p class="control-foot">
      KMeans 只读取四个特征，不读取真实类别标签。
    </p>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const model = defineModel({
  type: Number,
  required: true,
})

const props = defineProps({
  kMin: {
    type: Number,
    default: 2,
  },
  kMax: {
    type: Number,
    default: 8,
  },
  loading: {
    type: Boolean,
    default: false,
  },
  dirty: {
    type: Boolean,
    default: false,
  },
})

defineEmits(['run'])

const marks = computed(() => {
  const result = {}
  for (let value = props.kMin; value <= props.kMax; value += 1) {
    result[value] = String(value)
  }
  return result
})
</script>

<style scoped>
.cluster-control {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.k-readout {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 10px;
}

.control-eyebrow {
  color: var(--muted-light);
  font-family: var(--font-mono);
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 0.08em;
}

.k-value {
  margin-top: 4px;
  color: var(--ink);
  font-size: 32px;
  font-weight: 800;
  letter-spacing: -0.05em;
}

.k-readout-side {
  display: flex;
  align-items: center;
  gap: 7px;
}

.k-input {
  width: 86px;
}

.dirty-tag {
  padding: 4px 7px;
  border-radius: 999px;
  color: var(--warning);
  background: var(--warning-soft);
  font-size: 9px;
  font-weight: 700;
}

.k-slider {
  padding: 0 5px;
}

.control-note {
  display: flex;
  flex-direction: column;
  gap: 5px;
  padding: 12px;
  border: 1px solid var(--line);
  border-radius: var(--radius-sm);
  color: var(--muted);
  background: var(--surface-muted);
  font-size: 11px;
  line-height: 1.65;
}

.run-btn {
  width: 100%;
  min-height: 44px;
}

.control-foot {
  color: var(--muted-light);
  font-size: 10px;
  line-height: 1.6;
  text-align: center;
}

:deep(.el-slider__marks-text) {
  margin-top: 13px;
  color: var(--muted-light);
  font-family: var(--font-mono);
  font-size: 9px;
}
</style>
