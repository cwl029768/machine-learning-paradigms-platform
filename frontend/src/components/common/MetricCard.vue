<template>
  <div class="metric-card" :class="`accent-${accent}`">
    <p class="metric-label">{{ label }}</p>
    <p class="metric-value mono">
      {{ value }}<small v-if="suffix">{{ suffix }}</small>
    </p>
    <p v-if="hint" class="metric-hint">{{ hint }}</p>
  </div>
</template>

<script setup>
defineProps({
  label: {
    type: String,
    required: true,
  },
  value: {
    type: [String, Number],
    default: '—',
  },
  suffix: {
    type: String,
    default: '',
  },
  hint: {
    type: String,
    default: '',
  },
  accent: {
    type: String,
    default: 'blue',
  },
})
</script>

<style scoped>
.metric-card {
  position: relative;
  overflow: hidden;
  min-height: 112px;
  padding: 16px 17px;
  border: 1px solid var(--line);
  border-radius: var(--radius-md);
  background: var(--surface);
}

.metric-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  width: 3px;
  height: 100%;
  background: var(--primary);
}

.metric-label {
  color: var(--muted);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.04em;
}

.metric-value {
  margin-top: 10px;
  color: var(--ink);
  font-size: clamp(21px, 2.4vw, 27px);
  font-weight: 750;
  line-height: 1.15;
  letter-spacing: -0.04em;
  overflow-wrap: anywhere;
}

.metric-value small {
  margin-left: 4px;
  color: var(--muted);
  font-family: var(--font-sans);
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0;
}

.metric-hint {
  margin-top: 7px;
  color: var(--muted-light);
  font-size: 10px;
  line-height: 1.5;
}

.accent-cyan::before {
  background: var(--cyan);
}

.accent-violet::before {
  background: var(--violet);
}

.accent-green::before {
  background: var(--success);
}

.accent-amber::before {
  background: var(--warning);
}

.accent-red::before {
  background: var(--danger);
}
</style>
