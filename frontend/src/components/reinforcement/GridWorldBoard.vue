<template>
  <div v-if="environment" class="board-shell">
    <div class="board-topline">
      <span class="mono">10 × 10 GRID</span>
      <span class="board-legend-inline">
        <span class="inline-dot start" /> 起点
        <span class="inline-dot goal" /> 终点
        <span class="inline-dot obstacle" /> 障碍
      </span>
    </div>

    <div class="world-grid" :style="{ '--cols': environment.width }">
      <div
        v-for="cell in cells"
        :key="cell.key"
        class="grid-cell"
        :class="{
          'is-start': cell.isStart,
          'is-goal': cell.isGoal,
          'is-obstacle': cell.isObstacle,
          'is-path': cell.isPath,
          'is-agent': cell.isAgent,
        }"
        :aria-label="cell.label"
      >
        <span v-if="cell.isStart" class="cell-mark start-mark">S</span>
        <span v-else-if="cell.isGoal" class="cell-mark goal-mark">G</span>
        <span v-else-if="cell.isPath" class="path-index mono">{{ cell.pathOrder + 1 }}</span>
        <span v-if="cell.isAgent" class="agent-dot" />
      </div>
    </div>

    <div class="legend-row">
      <span><i class="legend-dot start" /> 起点 S</span>
      <span><i class="legend-dot goal" /> 终点 G</span>
      <span><i class="legend-dot obstacle" /> 障碍物</span>
      <span><i class="legend-dot path" /> 路径</span>
      <span><i class="legend-dot agent" /> 智能体</span>
    </div>

    <div class="board-foot mono">
      起点 ({{ environment.start[0] }}, {{ environment.start[1] }}) ·
      终点 ({{ environment.goal[0] }}, {{ environment.goal[1] }}) ·
      障碍 {{ environment.obstacles.length }} 个
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  environment: {
    type: Object,
    default: null,
  },
  path: {
    type: Array,
    default: () => [],
  },
  activeStep: {
    type: Number,
    default: 0,
  },
})

const cellKey = (row, col) => `${row}-${col}`

const obstacleSet = computed(
  () => new Set((props.environment?.obstacles || []).map(([row, col]) => cellKey(row, col))),
)

const pathOrderMap = computed(() => {
  const map = new Map()
  props.path.forEach(([row, col], index) => {
    map.set(cellKey(row, col), index)
  })
  return map
})

const agentPosition = computed(() => {
  if (props.path.length) {
    const index = Math.max(0, Math.min(props.activeStep, props.path.length - 1))
    return props.path[index]
  }
  return props.environment?.start || null
})

const cells = computed(() => {
  if (!props.environment) return []

  const { width, height, start, goal } = props.environment
  const result = []

  for (let row = 0; row < height; row += 1) {
    for (let col = 0; col < width; col += 1) {
      const key = cellKey(row, col)
      const isStart = start[0] === row && start[1] === col
      const isGoal = goal[0] === row && goal[1] === col
      const isObstacle = obstacleSet.value.has(key)
      const pathOrder = pathOrderMap.value.get(key)
      const isPath = pathOrder !== undefined
      const isAgent =
        agentPosition.value?.[0] === row && agentPosition.value?.[1] === col

      result.push({
        key,
        row,
        col,
        isStart,
        isGoal,
        isObstacle,
        isPath,
        pathOrder,
        isAgent,
        label: `第 ${row} 行第 ${col} 列${isStart ? '，起点' : ''}${isGoal ? '，终点' : ''}${isObstacle ? '，障碍物' : ''}`,
      })
    }
  }

  return result
})
</script>

<style scoped>
.board-shell {
  display: flex;
  flex-direction: column;
  gap: 11px;
}

.board-topline {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  color: var(--muted-light);
  font-size: 9px;
}

.board-legend-inline {
  display: flex;
  align-items: center;
  gap: 8px;
  font-family: var(--font-sans);
  font-size: 9px;
}

.inline-dot,
.legend-dot {
  display: inline-block;
  width: 7px;
  height: 7px;
  margin-right: 3px;
  border-radius: 2px;
  vertical-align: -1px;
}

.inline-dot.start,
.legend-dot.start {
  background: #34d399;
}

.inline-dot.goal,
.legend-dot.goal {
  background: #fbbf24;
}

.inline-dot.obstacle,
.legend-dot.obstacle {
  background: #64748b;
}

.legend-dot.path {
  background: #38bdf8;
}

.legend-dot.agent {
  border-radius: 50%;
  background: #ffffff;
  box-shadow: 0 0 0 2px #38bdf8;
}

.world-grid {
  display: grid;
  grid-template-columns: repeat(var(--cols), minmax(0, 1fr));
  gap: 4px;
  width: 100%;
  max-width: 550px;
  margin: 0 auto;
  padding: 10px;
  border: 1px solid rgba(148, 163, 184, 0.18);
  border-radius: 14px;
  background:
    radial-gradient(280px 200px at 50% 0%, rgba(37, 99, 235, 0.2), transparent 70%),
    #0b1220;
  box-shadow: inset 0 0 0 1px rgba(255, 255, 255, 0.02);
}

.grid-cell {
  position: relative;
  display: grid;
  place-items: center;
  aspect-ratio: 1;
  border: 1px solid rgba(148, 163, 184, 0.08);
  border-radius: 4px;
  background: #16233a;
  transition:
    background-color 150ms ease,
    border-color 150ms ease;
}

.grid-cell.is-obstacle {
  border-color: rgba(100, 116, 139, 0.1);
  background:
    repeating-linear-gradient(135deg, #273449 0, #273449 4px, #1d2a40 4px, #1d2a40 8px);
}

.grid-cell.is-path {
  border-color: rgba(56, 189, 248, 0.35);
  background: rgba(56, 189, 248, 0.18);
}

.grid-cell.is-start {
  border-color: rgba(52, 211, 153, 0.55);
  background: rgba(16, 185, 129, 0.24);
}

.grid-cell.is-goal {
  border-color: rgba(251, 191, 36, 0.6);
  background: rgba(245, 158, 11, 0.24);
}

.grid-cell.is-agent {
  z-index: 2;
}

.cell-mark {
  position: relative;
  z-index: 1;
  font-family: var(--font-mono);
  font-size: clamp(9px, 1.4vw, 12px);
  font-weight: 800;
}

.start-mark {
  color: #6ee7b7;
}

.goal-mark {
  color: #fcd34d;
}

.path-index {
  color: rgba(186, 230, 253, 0.5);
  font-size: 7px;
  line-height: 1;
}

.agent-dot {
  position: absolute;
  z-index: 3;
  width: 42%;
  height: 42%;
  border: 2px solid #ffffff;
  border-radius: 50%;
  background: #38bdf8;
  box-shadow:
    0 0 0 3px rgba(56, 189, 248, 0.22),
    0 0 14px rgba(56, 189, 248, 0.75);
}

.legend-row {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 10px;
  color: var(--muted);
  font-size: 9px;
}

.board-foot {
  color: var(--muted-light);
  font-size: 8px;
  text-align: center;
}

@media (max-width: 560px) {
  .board-legend-inline {
    display: none;
  }

  .world-grid {
    gap: 3px;
    padding: 7px;
  }

  .legend-row {
    gap: 7px;
  }
}
</style>
