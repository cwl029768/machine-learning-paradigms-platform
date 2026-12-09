<template>
  <div class="training-summary">
    <div class="summary-head">
      <div class="summary-status">
        <span class="status-badge" :class="{ 'is-success': result.success }">
          {{ result.success ? '已到达终点' : '尚未到达终点' }}
        </span>
        <span class="summary-copy">
          {{ result.success ? '贪心策略找到可行路径' : '训练完成，但贪心路径未成功到达终点' }}
        </span>
      </div>
      <span class="summary-time mono">{{ formatDuration(result.training_seconds) }}</span>
    </div>

    <div class="metric-grid">
      <MetricCard
        label="训练成功率"
        :value="formatPercent(result.training_success_rate)"
        :hint="`${result.successful_episodes} / ${result.config.episodes} episodes`"
        accent="cyan"
      />
      <MetricCard
        label="路径长度"
        :value="result.steps"
        suffix="步"
        :hint="`最短路径 ${result.shortest_path_length} 步`"
        accent="blue"
      />
      <MetricCard
        label="路径总奖励"
        :value="formatNumber(result.total_reward, 1)"
        hint="按最终路径重放"
        accent="violet"
      />
      <MetricCard
        label="训练轮数"
        :value="result.config.episodes"
        suffix="轮"
        :hint="`seed=${result.config.seed}`"
        accent="green"
      />
    </div>

    <el-alert
      v-if="!result.success"
      type="warning"
      :closable="false"
      show-icon
      title="未找到成功路径"
      description="可以增加训练轮数、提高探索率，或检查当前参数是否过于极端，然后重新训练。"
    />
    <div v-else class="success-note">
      <el-icon><CircleCheck /></el-icon>
      <span>
        最终路径 {{ result.steps }} 步，与 BFS 最短路径
        {{ result.shortest_path_length }} 步相比
        {{ result.steps === result.shortest_path_length ? '已达到最优' : `多 ${result.steps - result.shortest_path_length} 步` }}。
      </span>
    </div>

    <p class="summary-foot">
      训练成功率统计的是训练过程中成功到达终点的 episode 比例；路径由训练后的 Q 表贪心策略生成。
    </p>
  </div>
</template>

<script setup>
import MetricCard from '../common/MetricCard.vue'
import { formatDuration, formatNumber, formatPercent } from '../../utils/format'

defineProps({
  result: {
    type: Object,
    required: true,
  },
})
</script>

<style scoped>
.training-summary {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.summary-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}

.summary-status {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
}

.status-badge {
  display: inline-flex;
  align-items: center;
  padding: 4px 8px;
  border: 1px solid rgba(220, 38, 38, 0.16);
  border-radius: 999px;
  color: var(--danger);
  background: var(--danger-soft);
  font-size: 10px;
  font-weight: 800;
}

.status-badge.is-success {
  border-color: rgba(5, 150, 105, 0.16);
  color: var(--success);
  background: var(--success-soft);
}

.summary-copy {
  color: var(--muted);
  font-size: 11px;
}

.summary-time {
  color: var(--muted-light);
  font-size: 9px;
}

.success-note {
  display: flex;
  align-items: flex-start;
  gap: 7px;
  padding: 10px 12px;
  border: 1px solid rgba(5, 150, 105, 0.14);
  border-radius: var(--radius-sm);
  color: var(--success);
  background: var(--success-soft);
  font-size: 11px;
  line-height: 1.6;
}

.success-note .el-icon {
  margin-top: 2px;
  flex-shrink: 0;
}

.summary-foot {
  color: var(--muted-light);
  font-size: 10px;
  line-height: 1.6;
}

@media (max-width: 620px) {
  .summary-head {
    align-items: flex-start;
    flex-direction: column;
  }
}
</style>
