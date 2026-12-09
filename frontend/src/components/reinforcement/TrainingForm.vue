<template>
  <el-form :model="model" label-position="top" class="training-form" @submit.prevent>
    <div class="form-section-head">
      <span>训练参数</span>
      <span class="mono">Q-LEARNING</span>
    </div>

    <el-form-item label="训练轮数 Episodes" class="episodes-item">
      <el-input-number
        v-model="model.episodes"
        :min="limits.episodes[0]"
        :max="limits.episodes[1]"
        :step="100"
        controls-position="right"
      />
      <p class="field-hint">
        每个 episode 最多 200 步 · 当前 {{ model.episodes }} 轮
      </p>
    </el-form-item>

    <div class="rate-fields">
      <div v-for="field in rateFields" :key="field.name" class="rate-field">
        <div class="rate-head">
          <div>
            <span class="rate-label">{{ field.label }}</span>
            <span class="rate-symbol mono">{{ field.symbol }}</span>
          </div>
          <el-input-number
            v-model="model[field.name]"
            :min="limits[field.name][0]"
            :max="limits[field.name][1]"
            :step="field.step"
            :precision="field.precision"
            controls-position="right"
            size="small"
            class="rate-input"
          />
        </div>
        <el-slider
          v-model="model[field.name]"
          :min="limits[field.name][0]"
          :max="limits[field.name][1]"
          :step="field.step"
          :format-tooltip="field.formatTooltip"
        />
        <p class="field-hint">{{ field.hint }}</p>
      </div>
    </div>

    <div class="training-actions">
      <el-button
        type="primary"
        size="large"
        class="train-btn"
        :loading="loading"
        @click="handleSubmit"
      >
        <el-icon v-if="!loading"><VideoPlay /></el-icon>
        {{ hasResult ? '重新训练' : '开始训练' }}
      </el-button>
      <el-button text :disabled="loading" @click="$emit('reset')">恢复默认</el-button>
    </div>

    <p class="form-note">
      参数直接传给后端 Q-Learning；前端只负责展示训练结果与路径。
    </p>
  </el-form>
</template>

<script setup>
import { ElMessage } from 'element-plus'

const model = defineModel({
  type: Object,
  required: true,
})

const props = defineProps({
  limits: {
    type: Object,
    required: true,
  },
  loading: {
    type: Boolean,
    default: false,
  },
  hasResult: {
    type: Boolean,
    default: false,
  },
})

const emit = defineEmits(['submit', 'reset'])

const rateFields = [
  {
    name: 'alpha',
    label: '学习率',
    symbol: 'α',
    step: 0.01,
    precision: 2,
    hint: '控制新经验覆盖旧 Q 值的速度',
    formatTooltip: (value) => `α ${Number(value).toFixed(2)}`,
  },
  {
    name: 'gamma',
    label: '折扣因子',
    symbol: 'γ',
    step: 0.005,
    precision: 3,
    hint: '越接近 1，越重视长期回报',
    formatTooltip: (value) => `γ ${Number(value).toFixed(3)}`,
  },
  {
    name: 'epsilon',
    label: '探索率',
    symbol: 'ε',
    step: 0.05,
    precision: 2,
    hint: '以该概率随机探索，其余时间贪心利用',
    formatTooltip: (value) => `ε ${Number(value).toFixed(2)}`,
  },
]

function validateForm() {
  const { episodes, alpha, gamma, epsilon } = model.value
  const checks = [
    {
      ok: Number.isInteger(episodes) && episodes >= props.limits.episodes[0] && episodes <= props.limits.episodes[1],
      message: '训练轮数必须是范围内的整数',
    },
    {
      ok: Number(alpha) >= props.limits.alpha[0] && Number(alpha) <= props.limits.alpha[1],
      message: '学习率超出允许范围',
    },
    {
      ok: Number(gamma) >= props.limits.gamma[0] && Number(gamma) <= props.limits.gamma[1],
      message: '折扣因子超出允许范围',
    },
    {
      ok: Number(epsilon) >= props.limits.epsilon[0] && Number(epsilon) <= props.limits.epsilon[1],
      message: '探索率超出允许范围',
    },
  ]

  const failed = checks.find((check) => !check.ok)
  if (failed) {
    ElMessage.warning(failed.message)
    return false
  }
  return true
}

function handleSubmit() {
  if (!validateForm()) return
  emit('submit')
}
</script>

<style scoped>
.training-form {
  display: flex;
  flex-direction: column;
  gap: 11px;
}

.form-section-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-bottom: 4px;
  border-bottom: 1px solid var(--line);
  color: var(--ink-soft);
  font-size: 12px;
  font-weight: 800;
}

.form-section-head .mono {
  color: var(--muted-light);
  font-size: 9px;
  font-weight: 500;
  letter-spacing: 0.04em;
}

.episodes-item {
  margin-bottom: 2px;
}

.rate-fields {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.rate-field {
  padding: 10px 11px;
  border: 1px solid var(--line);
  border-radius: var(--radius-sm);
  background: var(--surface-muted);
}

.rate-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}

.rate-label {
  color: var(--ink-soft);
  font-size: 11px;
  font-weight: 700;
}

.rate-symbol {
  margin-left: 5px;
  color: var(--primary);
  font-size: 10px;
}

.rate-input {
  width: 92px;
}

.rate-field :deep(.el-slider) {
  margin: 2px 2px 0;
}

.field-hint {
  margin-top: 2px;
  color: var(--muted-light);
  font-size: 9px;
  line-height: 1.5;
}

.training-actions {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-top: 3px;
}

.train-btn {
  flex: 1;
  min-height: 44px;
}

.form-note {
  color: var(--muted-light);
  font-size: 10px;
  line-height: 1.6;
  text-align: center;
}
</style>
