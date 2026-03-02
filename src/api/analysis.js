import http from './http'

// 提交分析任务
export function runAnalysis(payload) {
  return http.post('/analysis', payload)
}

// 获取分析结果列表
export function fetchResults(params) {
  return http.get('/analysis/results', { params })
}

// 获取单个分析结果详情
export function fetchResultDetail(id) {
  return http.get(`/analysis/results/${id}`)
}

