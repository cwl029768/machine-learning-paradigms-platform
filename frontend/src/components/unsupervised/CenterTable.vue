<template>
  <el-table :data="centers" size="small" class="center-table" empty-text="暂无聚类中心">
    <el-table-column label="簇" width="62">
      <template #default="{ row }">
        <span class="cluster-id mono">C{{ row.cluster }}</span>
      </template>
    </el-table-column>
    <el-table-column label="样本数" prop="size" width="78" />
    <el-table-column
      v-for="(name, index) in featureNames"
      :key="name"
      :label="featureLabels[index] || name"
      min-width="112"
    >
      <template #default="{ row }">
        <span class="mono feature-value">
          {{ formatNumber(row.original_features[name], 3) }}
        </span>
      </template>
    </el-table-column>
  </el-table>
</template>

<script setup>
import { formatNumber } from '../../utils/format'

defineProps({
  centers: {
    type: Array,
    default: () => [],
  },
  featureNames: {
    type: Array,
    default: () => [],
  },
  featureLabels: {
    type: Array,
    default: () => [],
  },
})
</script>

<style scoped>
.center-table {
  width: 100%;
}

.cluster-id {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 28px;
  padding: 3px 6px;
  border-radius: 5px;
  color: var(--primary);
  background: var(--primary-soft);
  font-size: 10px;
  font-weight: 800;
}

.feature-value {
  color: var(--ink-soft);
  font-size: 11px;
}

:deep(.el-table__inner-wrapper::before) {
  display: none;
}
</style>
