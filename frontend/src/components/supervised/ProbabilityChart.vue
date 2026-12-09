<template>
  <BaseChart v-if="probabilities.length" :option="option" :height="220" />
  <EmptyState
    v-else
    title="等待预测"
    description="点击左侧预测按钮后，这里会显示后端返回的三类概率。"
  />
</template>

<script setup>
import { computed } from 'vue'
import BaseChart from '../charts/BaseChart.vue'
import EmptyState from '../common/EmptyState.vue'

const props = defineProps({
  probabilities: {
    type: Array,
    default: () => [],
  },
})

const classColors = {
  setosa: '#2563eb',
  versicolor: '#0891b2',
  virginica: '#7c3aed',
}

const option = computed(() => {
  const rows = [...props.probabilities].sort((a, b) => a.class_id - b.class_id)

  return {
    animationDuration: 420,
    grid: { left: 8, right: 66, top: 8, bottom: 8, containLabel: true },
    tooltip: {
      trigger: 'axis',
      axisPointer: { type: 'shadow' },
      valueFormatter: (value) => `${(Number(value) * 100).toFixed(2)}%`,
    },
    xAxis: {
      type: 'value',
      min: 0,
      max: 1,
      axisLabel: {
        color: '#94a3b8',
        fontSize: 10,
        formatter: (value) => `${Math.round(value * 100)}%`,
      },
      splitLine: { lineStyle: { color: '#eef2f7' } },
      axisLine: { show: false },
      axisTick: { show: false },
    },
    yAxis: {
      type: 'category',
      inverse: true,
      data: rows.map((item) => item.label),
      axisLabel: {
        color: '#334155',
        fontSize: 12,
        fontWeight: 600,
      },
      axisTick: { show: false },
      axisLine: { show: false },
    },
    series: [
      {
        type: 'bar',
        barWidth: 18,
        data: rows.map((item) => ({
          value: item.probability,
          itemStyle: {
            color: classColors[item.label] || '#2563eb',
            borderRadius: [0, 5, 5, 0],
          },
        })),
        showBackground: true,
        backgroundStyle: {
          color: '#f1f5f9',
          borderRadius: 5,
        },
        label: {
          show: true,
          position: 'right',
          color: '#475569',
          fontFamily: 'Consolas, monospace',
          fontSize: 11,
          fontWeight: 700,
          formatter: ({ value }) => `${(Number(value) * 100).toFixed(1)}%`,
        },
      },
    ],
  }
})
</script>
