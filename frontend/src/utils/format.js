export function formatNumber(value, digits = 4) {
  if (value === null || value === undefined || Number.isNaN(Number(value))) {
    return '—'
  }
  return Number(value).toFixed(digits)
}

export function formatPercent(value, digits = 1) {
  if (value === null || value === undefined || Number.isNaN(Number(value))) {
    return '—'
  }
  return `${(Number(value) * 100).toFixed(digits)}%`
}

export function formatDuration(seconds) {
  if (seconds === null || seconds === undefined || Number.isNaN(Number(seconds))) {
    return '—'
  }
  const value = Number(seconds)
  if (value < 1) {
    return `${Math.round(value * 1000)} ms`
  }
  return `${value.toFixed(2)} s`
}

export function formatCoordinate(position) {
  if (!Array.isArray(position) || position.length < 2) {
    return '—'
  }
  return `(${position[0]}, ${position[1]})`
}
