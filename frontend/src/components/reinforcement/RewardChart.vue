<template>
  <BaseChart v-if="history.length" :option="option" :height="330" />
  <EmptyState
    v-else
    title="尚未训练"
    description="设置参数并点击开始训练，后端会返回每个 episode 的累计奖励。"
  />
</template>

<script setup>
import { computed } from 'vue'
import BaseChart from '../charts/BaseChart.vue'
import EmptyState from '../common/EmptyState.vue'
import { movingAverage, sharedChartGrid, splitLineStyle } from '../../utils/chart'

const props = defineProps({
  history: {
    type: Array,
    default: () => [],
  },
})

const option = computed(() => {
  const average = movingAverage(props.history, 25)
  const episodes = props.history.map((_, index) => index + 1)

  return {
    animationDuration: 420,
    grid: { ...sharedChartGrid, top: 34, bottom: 34, left: 22, right: 28 },
    legend: {
      top: 0,
      right: 4,
      itemWidth: 12,
      itemHeight: 7,
      textStyle: { color: '#64748b', fontSize: 10 },
      data: ['每轮奖励', '25 轮移动平均'],
    },
    tooltip: {
      trigger: 'axis',
      axisPointer: { type: 'line', lineStyle: { color: '#cbd5e1' } },
      backgroundColor: '#0f172a',
      borderWidth: 0,
      textStyle: { color: '#e2e8f0', fontSize: 11 },
      valueFormatter: (value) => Number(value).toFixed(2),
    },
    xAxis: {
      type: 'category',
      data: episodes,
      boundaryGap: false,
      axisLabel: { color: '#94a3b8', fontSize: 9 },
      axisLine: { lineStyle: { color: '#cbd5e1' } },
      axisTick: { show: false },
    },
    yAxis: {
      type: 'value',
      name: 'Episode reward',
      nameTextStyle: { color: '#94a3b8', fontSize: 9 },
      axisLabel: { color: '#94a3b8', fontSize: 9 },
      splitLine: splitLineStyle,
      axisLine: { show: false },
    },
    series: [
      {
        name: '每轮奖励',
        type: 'line',
        data: props.history,
        showSymbol: false,
        sampling: 'lttb',
        lineStyle: { width: 1, color: 'rgba(100, 116, 139, 0.3)' },
        itemStyle: { color: '#94a3b8' },
        emphasis: { disabled: true },
      },
      {
        name: '25 轮移动平均',
        type: 'line',
        data: average,
        showSymbol: false,
        smooth: true,
        sampling: 'lttb',
        lineStyle: { width: 2.5, color: '#0891b2' },
        itemStyle: { color: '#0891b2' },
        areaStyle: {
          color: {
            type: 'linear',
            x: 0,
            y: 0,
            x2: 0,
            y2: 1,
            colorStops: [
              { offset: 0, color: 'rgba(8, 145, 178, 0.16)' },
              { offset: 1, color: 'rgba(8, 145, 178, 0.01)' },
            ],
          },
        },
      },
    ],
  }
})
</script>
