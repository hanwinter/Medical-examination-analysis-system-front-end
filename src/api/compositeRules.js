import http from './http'

export function fetchCompositeRules(params) {
  return http.get('/composite-rules', { params })
}

export function fetchCompositeRule(id) {
  return http.get(`/composite-rules/${id}`)
}

export function createCompositeRule(data) {
  return http.post('/composite-rules', data)
}

export function updateCompositeRule(id, data) {
  return http.put(`/composite-rules/${id}`, data)
}

export function deleteCompositeRule(id) {
  return http.delete(`/composite-rules/${id}`)
}

