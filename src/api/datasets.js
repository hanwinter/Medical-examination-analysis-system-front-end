import http from './http'

// 获取数据集列表（后端实现后可直接调用）
export function fetchDatasets(params) {
  return http.get('/datasets', { params })
}

// 上传数据集
export function uploadDataset(formData) {
  return http.post('/datasets', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  })
}

// 删除数据集
export function deleteDataset(id) {
  return http.delete(`/datasets/${id}`)
}

