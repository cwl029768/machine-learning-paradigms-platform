<template>
  <div class="confusion-wrap">
    <div class="matrix-heading">
      <div>
        <p class="matrix-title">混淆矩阵</p>
        <p class="matrix-subtitle">行：真实类别 · 列：预测类别</p>
      </div>
      <span class="matrix-total mono">{{ total }} samples</span>
    </div>

    <table class="confusion-table">
      <thead>
        <tr>
          <th class="corner">真实↓ / 预测→</th>
          <th v-for="name in classNames" :key="`head-${name}`">{{ name }}</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="(row, rowIndex) in matrix" :key="`row-${rowIndex}`">
          <th>{{ classNames[rowIndex] || `class ${rowIndex}` }}</th>
          <td
            v-for="(value, columnIndex) in row"
            :key="`cell-${rowIndex}-${columnIndex}`"
            :style="cellStyle(value)"
            :aria-label="`真实 ${classNames[rowIndex]}，预测 ${classNames[columnIndex]}：${value}`"
          >
            {{ value }}
          </td>
        </tr>
      </tbody>
    </table>

    <div class="matrix-legend">
      <span>数量</span>
      <span class="legend-scale" aria-hidden="true">
        <i v-for="index in 6" :key="index" :style="{ opacity: 0.12 + index * 0.13 }" />
      </span>
      <span>多</span>
      <span class="legend-note">测试集共 {{ total }} 条</span>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  matrix: {
    type: Array,
    default: () => [],
  },
  classNames: {
    type: Array,
    default: () => [],
  },
})

const total = computed(() =>
  props.matrix.reduce(
    (sum, row) => sum + row.reduce((rowSum, value) => rowSum + Number(value), 0),
    0,
  ),
)

const maxValue = computed(() => {
  const values = props.matrix.flat().map(Number)
  return Math.max(1, ...values)
})

function cellStyle(value) {
  const ratio = Number(value) / maxValue.value
  const alpha = 0.06 + ratio * 0.76
  return {
    backgroundColor: `rgba(37, 99, 235, ${alpha.toFixed(3)})`,
    color: ratio > 0.52 ? '#ffffff' : '#0f172a',
  }
}
</script>

<style scoped>
.confusion-wrap {
  min-width: 0;
}

.matrix-heading {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 12px;
  margin-bottom: 12px;
}

.matrix-title {
  color: var(--ink);
  font-size: 13px;
  font-weight: 800;
}

.matrix-subtitle {
  margin-top: 3px;
  color: var(--muted-light);
  font-size: 10px;
}

.matrix-total {
  color: var(--muted);
  font-size: 10px;
}

.confusion-table {
  width: 100%;
  border-spacing: 5px;
  table-layout: fixed;
}

.confusion-table th {
  color: var(--muted);
  font-size: 10px;
  font-weight: 700;
  text-align: center;
}

.confusion-table thead th:not(.corner) {
  padding-bottom: 2px;
}

.confusion-table .corner {
  width: 78px;
  color: var(--muted-light);
  font-size: 9px;
  font-weight: 500;
  text-align: left;
}

.confusion-table tbody th {
  text-align: right;
}

.confusion-table td {
  height: 52px;
  border-radius: 7px;
  font-family: var(--font-mono);
  font-size: 15px;
  font-weight: 800;
  text-align: center;
  transition: background-color 180ms ease;
}

.matrix-legend {
  display: flex;
  align-items: center;
  gap: 7px;
  margin-top: 10px;
  color: var(--muted-light);
  font-family: var(--font-mono);
  font-size: 9px;
}

.legend-scale {
  display: inline-flex;
  gap: 2px;
}

.legend-scale i {
  display: block;
  width: 13px;
  height: 8px;
  border-radius: 2px;
  background: var(--primary);
}

.legend-note {
  margin-left: auto;
  font-family: var(--font-sans);
}

@media (max-width: 430px) {
  .confusion-table .corner {
    width: 54px;
    font-size: 8px;
  }

  .confusion-table td {
    height: 44px;
    font-size: 13px;
  }
}
</style>
