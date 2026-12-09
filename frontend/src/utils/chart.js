export const chartPalette = [
  '#2563eb',
  '#0891b2',
  '#7c3aed',
  '#d97706',
  '#059669',
  '#db2777',
  '#0f766e',
  '#64748b',
]

export function movingAverage(values, windowSize = 25) {
  if (!Array.isArray(values) || values.length === 0) {
    return []
  }

  const size = Math.max(1, Math.min(windowSize, values.length))
  const result = []
  let windowSum = 0

  for (let index = 0; index < values.length; index += 1) {
    windowSum += Number(values[index])
    if (index >= size) {
      windowSum -= Number(values[index - size])
    }
    const count = Math.min(index + 1, size)
    result.push(windowSum / count)
  }

  return result
}

export const sharedChartGrid = {
  left: 16,
  right: 24,
  top: 34,
  bottom: 30,
  containLabel: true,
}

export const axisLineStyle = {
  lineStyle: {
    color: '#cbd5e1',
  },
}

export const splitLineStyle = {
  lineStyle: {
    color: '#eef2f7',
  },
}
