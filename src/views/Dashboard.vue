<template>
  <div class="page">
    <h2 class="page-title">概览仪表盘</h2>
    <el-row :gutter="16">
      <el-col :span="6">
        <el-card shadow="hover">
          <div class="metric-label">已导入数据集</div>
          <div class="metric-value">{{ summary.datasetCount }}</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover">
          <div class="metric-label">已完成分析</div>
          <div class="metric-value">{{ summary.completedAnalysisCount }}</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover">
          <div class="metric-label">进行中的任务</div>
          <div class="metric-value">{{ summary.runningAnalysisCount }}</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover">
          <div class="metric-label">最近更新时间</div>
          <div class="metric-value small">
            {{ summary.lastUpdated || '暂未获取' }}
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-card class="section-card" shadow="never">
      <template #header>
        <div class="card-header">
          <span>最近分析任务</span>
          <el-button type="primary" link @click="$router.push('/results')">
            查看全部
          </el-button>
        </div>
      </template>

      <el-empty description="后端接入后，这里会展示最近的分析任务和结果" />
    </el-card>
  </div>
</template>

<script>
export default {
  name: 'DashboardPage',
  data() {
    return {
      summary: {
        datasetCount: 0,
        completedAnalysisCount: 0,
        runningAnalysisCount: 0,
        lastUpdated: ''
      }
    }
  },
  created() {
    // 预留：后端接入后在此调用概要统计接口
    // e.g. apiDashboard.fetchSummary().then(...)
  }
}
</script>

<style scoped>
.page {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.page-title {
  margin: 0 0 8px;
  font-size: 20px;
  font-weight: 600;
}

.metric-label {
  font-size: 13px;
  color: #6b7280;
  margin-bottom: 4px;
}

.metric-value {
  font-size: 24px;
  font-weight: 600;
}

.metric-value.small {
  font-size: 14px;
  font-weight: 500;
}

.section-card {
  margin-top: 12px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>

