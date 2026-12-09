import { ref } from 'vue'

/**
 * 统一管理异步请求的 loading 与错误，避免每个页面重复写 try/catch。
 * error 由调用方在页面中统一展示。
 */
export function useAsyncTask(task) {
  const loading = ref(false)
  const error = ref('')

  async function run(...args) {
    loading.value = true
    error.value = ''

    try {
      return await task(...args)
    } catch (err) {
      error.value = err?.message || '操作失败，请稍后重试。'
      throw err
    } finally {
      loading.value = false
    }
  }

  function clearError() {
    error.value = ''
  }

  return { loading, error, run, clearError }
}
