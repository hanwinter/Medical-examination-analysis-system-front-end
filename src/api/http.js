import axios from 'axios'

// 这里预留后端基础地址，后续可以与 Python 项目约定后再调整
const baseURL = process.env.VUE_APP_API_BASE_URL || 'http://localhost:8000/api'

const http = axios.create({
  baseURL,
  timeout: 30000
})

// 预留请求拦截器（例如添加鉴权 token）
http.interceptors.request.use(
  (config) => config,
  (error) => Promise.reject(error)
)

// 预留响应拦截器（统一错误处理等）
http.interceptors.response.use(
  (response) => response,
  (error) => Promise.reject(error)
)

export default http

