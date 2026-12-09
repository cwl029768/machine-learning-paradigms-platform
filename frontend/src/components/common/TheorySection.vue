<template>
  <section class="theory-section" :class="`accent-${accent}`">
    <header class="theory-head">
      <div>
        <p class="theory-eyebrow">{{ eyebrow }}</p>
        <h2>{{ title }}</h2>
        <p class="theory-lead">{{ lead }}</p>
      </div>
      <span class="theory-tag">{{ tag }}</span>
    </header>

    <div class="theory-body">
      <slot />
    </div>
  </section>
</template>

<script setup>
defineProps({
  eyebrow: {
    type: String,
    default: 'ALGORITHM PRIMER',
  },
  title: {
    type: String,
    required: true,
  },
  lead: {
    type: String,
    default: '',
  },
  tag: {
    type: String,
    default: 'THEORY',
  },
  accent: {
    type: String,
    default: 'blue',
  },
})
</script>
