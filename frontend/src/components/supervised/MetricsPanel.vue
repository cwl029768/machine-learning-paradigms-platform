<template>
  <div class="metrics-panel">
    <div class="metric-grid">
      <MetricCard
        label="测试集准确率"
        :value="formatPercent(metrics.accuracy)"
        hint="真实留出测试集"
        accent="blue"
      />
      <MetricCard
        label="宏平均 F1"
        :value="formatPercent(metrics.macro_f1)"
        hint="三类等权平均"
        accent="cyan"
      />
      <MetricCard
        label="宏平均精确率"
        :value="formatPercent(metrics.macro_precision)"
        hint="Precision"
        accent="violet"
      />
      <MetricCard
        label="测试样本"
        :value="metrics.test_samples"
        suffix="条"
        hint="固定测试集"
        accent="green"
      />
    </div>

    <div class="model-meta">
      <div>
        <span class="meta-label">模型</span>
        <strong>{{ model.algorithm }}</strong>
        <span class="meta-sep">·</span>
        <span>{{ model.scaler }}</span>
        <span class="meta-sep">·</span>
        <span class="mono">max_iter={{ model.max_iter }}</span>
      </div>
      <div>
        <span class="meta-label">划分</span>
        <span class="mono">{{ split.train_size }} train / {{ split.test_size }} test</span>
        <span class="meta-sep">·</span>
        <span>分层抽样</span>
        <span class="meta-sep">·</span>
        <span class="mono">seed={{ split.random_state }}</span>
      </div>
    </div>

    <div class="recall-line">
      <span>宏平均召回率</span>
      <strong class="mono">{{ formatPercent(metrics.macro_recall) }}</strong>
      <span class="recall-note">指标由后端在测试集上计算</span>
    </div>
  </div>
</template>

<script setup>
import MetricCard from '../common/MetricCard.vue'
import { formatPercent } from '../../utils/format'

defineProps({
  metrics: {
    type: Object,
    required: true,
  },
  model: {
    type: Object,
    required: true,
  },
  split: {
    type: Object,
    required: true,
  },
})
</script>

<style scoped>
.metrics-panel {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.model-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 10px 24px;
  padding: 12px 14px;
  border: 1px solid var(--line);
  border-radius: var(--radius-sm);
  background: var(--surface-muted);
  color: var(--muted);
  font-size: 11px;
  line-height: 1.6;
}

.model-meta strong {
  color: var(--ink-soft);
}

.meta-label {
  margin-right: 6px;
  color: var(--muted-light);
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.04em;
  text-transform: uppercase;
}

.meta-sep {
  margin: 0 4px;
  color: var(--line-strong);
}

.recall-line {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 9px 12px;
  border-radius: 8px;
  color: var(--muted);
  background: var(--primary-soft);
  font-size: 11px;
}

.recall-line strong {
  color: var(--primary-dark);
}

.recall-note {
  margin-left: auto;
  color: var(--muted-light);
  font-size: 10px;
}

@media (max-width: 580px) {
  .recall-note {
    display: none;
  }
}
</style>
