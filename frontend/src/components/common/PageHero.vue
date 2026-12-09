<template>
  <section class="page-hero" :class="{ 'is-large': size === 'large' }">
    <div class="hero-grid" aria-hidden="true" />
    <div class="hero-orbit" aria-hidden="true">
      <span class="orbit-ring ring-one" />
      <span class="orbit-ring ring-two" />
      <span class="orbit-core" />
    </div>

    <div class="hero-copy">
      <p class="hero-eyebrow">{{ eyebrow }}</p>
      <h1>{{ title }}</h1>
      <p class="hero-description">{{ description }}</p>

      <div v-if="$slots.meta" class="hero-meta">
        <slot name="meta" />
      </div>

      <div v-if="$slots.actions" class="hero-actions">
        <slot name="actions" />
      </div>
    </div>
  </section>
</template>

<script setup>
defineProps({
  eyebrow: {
    type: String,
    default: '',
  },
  title: {
    type: String,
    required: true,
  },
  description: {
    type: String,
    default: '',
  },
  size: {
    type: String,
    default: 'default',
  },
})
</script>

<style scoped>
.page-hero {
  position: relative;
  overflow: hidden;
  isolation: isolate;
  padding: 38px 42px;
  border: 1px solid rgba(148, 163, 184, 0.16);
  border-radius: var(--radius-xl);
  color: #f8fafc;
  background:
    radial-gradient(720px 360px at 88% 20%, rgba(37, 99, 235, 0.34), transparent 65%),
    radial-gradient(560px 320px at 10% 100%, rgba(8, 145, 178, 0.2), transparent 60%),
    linear-gradient(135deg, #0a1120 0%, #101b31 58%, #0b1a2b 100%);
  box-shadow: 0 20px 50px rgba(11, 18, 32, 0.16);
}

.page-hero.is-large {
  padding: 62px 54px 56px;
}

.hero-grid {
  position: absolute;
  inset: 0;
  z-index: -1;
  opacity: 0.42;
  background-image:
    linear-gradient(rgba(148, 163, 184, 0.08) 1px, transparent 1px),
    linear-gradient(90deg, rgba(148, 163, 184, 0.08) 1px, transparent 1px);
  background-size: 34px 34px;
  mask-image: linear-gradient(to bottom right, #000 20%, transparent 78%);
}

.hero-orbit {
  position: absolute;
  top: 50%;
  right: 7%;
  width: 250px;
  height: 250px;
  transform: translateY(-50%);
  opacity: 0.7;
  pointer-events: none;
}

.orbit-ring,
.orbit-core {
  position: absolute;
  border-radius: 50%;
}

.ring-one {
  inset: 8%;
  border: 1px solid rgba(125, 211, 252, 0.22);
}

.ring-two {
  inset: 26%;
  border: 1px solid rgba(129, 140, 248, 0.28);
}

.orbit-core {
  inset: 45%;
  background: rgba(56, 189, 248, 0.55);
  box-shadow:
    0 0 0 12px rgba(56, 189, 248, 0.06),
    0 0 60px rgba(56, 189, 248, 0.26);
}

.hero-copy {
  position: relative;
  z-index: 1;
  max-width: 760px;
}

.hero-eyebrow {
  margin-bottom: 14px;
  color: #7dd3fc;
  font-family: var(--font-mono);
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 0.16em;
}

h1 {
  max-width: 820px;
  font-size: clamp(30px, 4.2vw, 46px);
  font-weight: 800;
  line-height: 1.15;
  letter-spacing: -0.035em;
}

.is-large h1 {
  font-size: clamp(34px, 4.4vw, 52px);
  max-width: 900px;
  line-height: 1.12;
}

.hero-description {
  max-width: 680px;
  margin-top: 16px;
  color: #aebbd0;
  font-size: 14px;
  line-height: 1.8;
}

.is-large .hero-description {
  font-size: 15px;
}

.hero-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 22px;
}

.hero-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 28px;
}

@media (max-width: 760px) {
  .page-hero,
  .page-hero.is-large {
    padding: 30px 24px;
    border-radius: var(--radius-lg);
  }

  .hero-orbit {
    right: -110px;
    opacity: 0.38;
  }

  .hero-description {
    font-size: 13px;
  }
}
</style>
