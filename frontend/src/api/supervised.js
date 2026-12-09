import http from './http'

export function getSupervisedMetrics() {
  return http.get('/supervised/metrics')
}

export function predictIris(payload) {
  return http.post('/supervised/predict', payload)
}
