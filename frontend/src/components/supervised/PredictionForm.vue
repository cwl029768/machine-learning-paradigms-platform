<template>
  <el-form
    ref="formRef"
    :model="model"
    :rules="rules"
    label-position="top"
    class="prediction-form"
    @submit.prevent
  >
    <div class="feature-grid">
      <el-form-item
        v-for="feature in features"
        :key="feature.name"
        :label="feature.label"
        :prop="feature.name"
      >
        <el-input-number
          v-model="model[feature.name]"
          :min="0"
          :max="30"
          :step="0.1"
          :precision="1"
          controls-position="right"
          class="feature-input"
        />
        <p class="field-hint">{{ rangeHint(feature.name) }}</p>
      </el-form-item>
    </div>

    <div class="preset-area">
      <div class="preset-head">
        <span>快速填入真实训练样本</span>
        <span class="preset-source">来自后端</span>
      </div>
      <div v-if="presets.length" class="preset-list">
        <button
          v-for="preset in presets"
          :key="preset.class_id"
          type="button"
          class="preset-chip"
          @click="applyPreset(preset)"
        >
          <span class="preset-dot" :class="`class-${preset.class_id}`" />
          {{ preset.label }}
        </button>
      </div>
      <p v-else class="preset-empty">模型指标加载后可一键填入三类真实样本。</p>
    </div>

    <el-button
      type="primary"
      size="large"
      class="submit-btn"
      :loading="loading"
      @click="handleSubmit"
    >
      <el-icon v-if="!loading"><DataAnalysis /></el-icon>
      预测类别
    </el-button>

    <p class="form-note">
      预测请求通过 Axios 发送到 FastAPI，前端不包含模型或本地推演逻辑。
    </p>
  </el-form>
</template>

<script setup>
import { computed, ref } from 'vue'
import { ElMessage } from 'element-plus'

const model = defineModel({
  type: Object,
  required: true,
})

const props = defineProps({
  presets: {
    type: Array,
    default: () => [],
  },
  ranges: {
    type: Array,
    default: () => [],
  },
  loading: {
    type: Boolean,
    default: false,
  },
})

const emit = defineEmits(['submit'])
const formRef = ref(null)

const features = [
  { name: 'sepal_length', label: '花萼长度', unit: 'cm' },
  { name: 'sepal_width', label: '花萼宽度', unit: 'cm' },
  { name: 'petal_length', label: '花瓣长度', unit: 'cm' },
  { name: 'petal_width', label: '花瓣宽度', unit: 'cm' },
]

const rules = Object.fromEntries(
  features.map((feature) => [
    feature.name,
    [
      { required: true, message: `请输入${feature.label}`, trigger: 'blur' },
      {
        type: 'number',
        min: 0,
        max: 30,
        message: '输入范围应为 0–30 cm',
        trigger: 'change',
      },
    ],
  ]),
)

const rangeMap = computed(() =>
  Object.fromEntries((props.ranges || []).map((range) => [range.name, range])),
)

function rangeHint(name) {
  const range = rangeMap.value[name]
  if (!range) return '单位：cm · 允许范围 0–30'
  return `训练集范围 ${Number(range.min).toFixed(1)}–${Number(range.max).toFixed(1)} cm`
}

function applyPreset(preset) {
  Object.assign(model.value, preset.features)
  formRef.value?.clearValidate()
}

async function handleSubmit() {
  if (!formRef.value) return

  try {
    await formRef.value.validate()
  } catch {
    ElMessage.warning('请检查四个特征的输入值')
    return
  }

  emit('submit')
}
</script>

<style scoped>
.prediction-form {
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.feature-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 4px 14px;
}

.feature-grid :deep(.el-form-item) {
  margin-bottom: 10px;
}

.feature-grid :deep(.el-form-item__label) {
  padding-bottom: 5px;
  font-size: 12px;
}

.feature-input {
  width: 100%;
}

.field-hint {
  margin-top: 4px;
  color: var(--muted-light);
  font-family: var(--font-mono);
  font-size: 9px;
  line-height: 1.4;
}

.preset-area {
  padding: 13px;
  border: 1px solid var(--line);
  border-radius: var(--radius-sm);
  background: var(--surface-muted);
}

.preset-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  color: var(--ink-soft);
  font-size: 11px;
  font-weight: 700;
}

.preset-source {
  color: var(--muted-light);
  font-family: var(--font-mono);
  font-size: 9px;
  font-weight: 500;
}

.preset-list {
  display: flex;
  flex-wrap: wrap;
  gap: 7px;
  margin-top: 9px;
}

.preset-chip {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 7px 10px;
  border: 1px solid var(--line);
  border-radius: 8px;
  color: var(--ink-soft);
  background: #ffffff;
  font-size: 11px;
  font-weight: 600;
  cursor: pointer;
  transition:
    border-color 150ms ease,
    background-color 150ms ease;
}

.preset-chip:hover {
  border-color: rgba(37, 99, 235, 0.35);
  background: var(--primary-soft);
}

.preset-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--primary);
}

.preset-dot.class-1 {
  background: var(--cyan);
}

.preset-dot.class-2 {
  background: var(--violet);
}

.preset-empty {
  margin-top: 8px;
  color: var(--muted-light);
  font-size: 11px;
}

.submit-btn {
  width: 100%;
  min-height: 46px;
}

.form-note {
  color: var(--muted-light);
  font-size: 10px;
  line-height: 1.6;
  text-align: center;
}

@media (max-width: 420px) {
  .feature-grid {
    grid-template-columns: 1fr;
  }
}
</style>
