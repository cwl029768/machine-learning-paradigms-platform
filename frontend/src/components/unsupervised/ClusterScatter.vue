<template>
  <BaseChart :option="option" :height="420" />
</template>

<script setup>
import { computed } from 'vue'
import BaseChart from '../charts/BaseChart.vue'
import { chartPalette, sharedChartGrid, splitLineStyle } from '../../utils/chart'

const props = defineProps({
  points: {
    type: Array,
    default: () => [],
  },
  centers: {
    type: Array,
    default: () => [],
  },
  explainedVariance: {
    type: Array,
    default: () => [],
  },
  k: {
    type: Number,
    default: 3,
  },
})

const option = computed(() => {
  const groups = Array.from({ length: props.k }, () => [])
  props.points.forEach((point) => {
    if (groups[point.cluster]) {
      groups[point.cluster].push([point.x, point.y, point.sample_index])
    }
  })

  const series = groups.map((data, index) => ({
    name: `Cluster ${index}`,
    type: 'scatter',
    data,
    symbolSize: 9,
    itemStyle: {
      color: chartPalette[index % chartPalette.length],
      opacity: 0.78,
    },
    emphasis: {
      focus: 'series',
      itemStyle: {
        borderColor: '#ffffff',
        borderWidth: 1,
        opacity: 1,
      },
    },
  }))

  series.push({
    name: '聚类中心',
    type: 'scatter',
    data: props.centers.map((center) => [center.x, center.y, center.cluster]),
    symbol: 'diamond',
    symbolSize: 18,
    z: 10,
    itemStyle: {
      color: '#0f172a',
      borderColor: '#ffffff',
      borderWidth: 2,
    },
    label: {
      show: true,
      position: 'top',
      distance: 5,
      color: '#0f172a',
      fontSize: 9,
      fontWeight: 700,
      formatter: ({ data }) => `C${data[2]}`,
    },
    emphasis: {
      scale: 1.2,
    },
  })

  const pc1 = Number(props.explainedVariance?.[0] || 0) * 100
  const pc2 = Number(props.explainedVariance?.[1] || 0) * 100

  return {
    animationDuration: 400,
    color: chartPalette,
    grid: { ...sharedChartGrid, top: 20, bottom: 64, right: 26 },
    legend: {
      bottom: 0,
      type: 'scroll',
      textStyle: { color: '#64748b', fontSize: 10 },
      itemWidth: 9,
      itemHeight: 9,
    },
    tooltip: {
      trigger: 'item',
      confine: true,
      backgroundColor: '#0f172a',
      borderWidth: 0,
      textStyle: { color: '#e2e8f0', fontSize: 11 },
      formatter: (params) => {
        if (params.seriesName === '聚类中心') {
          return `${params.marker} 聚类中心 C${params.data[2]}<br/>PC1 ${Number(params.data[0]).toFixed(2)} · PC2 ${Number(params.data[1]).toFixed(2)}`
        }
        return `${params.marker} ${params.seriesName} · 样本 #${params.data[2]}<br/>PC1 ${Number(params.data[0]).toFixed(2)} · PC2 ${Number(params.data[1]).toFixed(2)}`
      },
    },
    xAxis: {
      type: 'value',
      name: `PC1 · ${pc1.toFixed(1)}%`,
      nameLocation: 'middle',
      nameGap: 28,
      nameTextStyle: { color: '#64748b', fontSize: 10 },
      axisLabel: { color: '#94a3b8', fontSize: 10 },
      splitLine: splitLineStyle,
      axisLine: { lineStyle: { color: '#cbd5e1' } },
    },
    yAxis: {
      type: 'value',
      name: `PC2 · ${pc2.toFixed(1)}%`,
      nameLocation: 'middle',
      nameGap: 34,
      nameTextStyle: { color: '#64748b', fontSize: 10 },
      axisLabel: { color: '#94a3b8', fontSize: 10 },
      splitLine: splitLineStyle,
      axisLine: { lineStyle: { color: '#cbd5e1' } },
    },
    series,
  }
})
</script>
