import http from './http'

export function getUnsupervisedInfo() {
  return http.get('/unsupervised/info')
}

export function clusterIris(k) {
  return http.post('/unsupervised/cluster', { k })
}
