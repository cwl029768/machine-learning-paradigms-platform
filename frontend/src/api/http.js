import axios from 'axios'

export class ApiError extends Error {
  constructor(message, options = {}) {
    super(message)
    this.name = 'ApiError'
    this.status = options.status ?? null
    this.details = options.details ?? null
    this.fieldErrors = options.fieldErrors ?? []
  }
}

const http = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '/api',
  timeout: 90000,
  headers: {
    'Content-Type': 'application/json',
  },
})

function notifyApiState(online) {
  if (typeof window === 'undefined') return
  window.dispatchEvent(
    new CustomEvent(online ? 'ml-api-online' : 'ml-api-offline'),
  )
}

http.interceptors.response.use(
  (response) => {
    const payload = response.data

    if (payload && typeof payload === 'object' && 'code' in payload) {
      if (payload.code !== 0) {
        throw new ApiError(payload.message || '请求失败', {
          status: response.status,
          details: payload.data,
          fieldErrors: payload.data?.errors || [],
        })
      }
      notifyApiState(true)
      return payload.data
    }

    notifyApiState(true)
    return payload
  },
  (error) => {
    if (axios.isCancel(error)) {
      return Promise.reject(error)
    }

    if (error.response) {
      const payload = error.response.data
      const fieldErrors = payload?.data?.errors || []
      const hasEnvelope =
        payload && typeof payload === 'object' && 'code' in payload
      notifyApiState(hasEnvelope || error.response.status < 500)

      const message =
        payload?.message ||
        (fieldErrors.length
          ? '请求参数校验失败'
          : error.response.status >= 500
            ? `后端服务不可用或异常（HTTP ${error.response.status}），请确认 FastAPI 已启动。`
            : `请求失败（HTTP ${error.response.status}）`)

      return Promise.reject(
        new ApiError(message, {
          status: error.response.status,
          details: payload?.data,
          fieldErrors,
        }),
      )
    }

    notifyApiState(false)

    if (error.code === 'ECONNABORTED') {
      return Promise.reject(new ApiError('请求超时，请稍后重试。'))
    }

    return Promise.reject(
      new ApiError('无法连接后端服务，请确认 FastAPI 已在 127.0.0.1:8000 启动。'),
    )
  },
)

export default http
