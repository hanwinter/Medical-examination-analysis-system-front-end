import http from './http'

// 获取单一规则列表
export function fetchSingleRules(params) {
  return http.get('/single-rules', { params })
}

// 获取单条规则详情
export function fetchSingleRule(id) {
  return http.get(`/single-rules/${id}`)
}

// 新增单一规则
export function createSingleRule(data) {
  return http.post('/single-rules', data)
}

// 更新单一规则
export function updateSingleRule(id, data) {
  return http.put(`/single-rules/${id}`, data)
}

// 删除单一规则
export function deleteSingleRule(id) {
  return http.delete(`/single-rules/${id}`)
}

