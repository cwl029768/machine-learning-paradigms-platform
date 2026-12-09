import http from './http'

export function getRLEnvironment() {
  return http.get('/rl/environment')
}

export function trainQLearning(payload) {
  return http.post('/rl/train', payload)
}
