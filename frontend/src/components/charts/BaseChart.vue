<template>
  <div ref="chartEl" class="base-chart" :style="{ height: `${height}px` }" />
</template>

<script setup>
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import * as echarts from 'echarts'

const props = defineProps({
  option: {
    type: Object,
    default: () => ({}),
  },
  height: {
    type: Number,
    default: 320,
  },
})

const chartEl = ref(null)
let chart = null
let resizeObserver = null

function render(option) {
  if (!chart) return
  chart.setOption(option || {}, true)
}

onMounted(() => {
  if (!chartEl.value) return

  chart = echarts.init(chartEl.value)
  render(props.option)

  resizeObserver = new ResizeObserver(() => {
    chart?.resize()
  })
  resizeObserver.observe(chartEl.value)
})

watch(
  () => props.option,
  (nextOption) => render(nextOption),
  { deep: true },
)

onBeforeUnmount(() => {
  resizeObserver?.disconnect()
  resizeObserver = null
  chart?.dispose()
  chart = null
})
</script>

<style scoped>
.base-chart {
  width: 100%;
  min-height: 160px;
}
</style>
