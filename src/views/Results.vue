<template>
  <div class="page">
    <h2 class="page-title">历史记录与报告</h2>

    <el-card shadow="never" class="section-card">
      <el-table
        :data="results"
        border
        style="width: 100%"
        :empty-text="'后端接入后，这里会展示历史体检与分析结果列表'"
      >
        <el-table-column prop="id" label="任务ID" width="160" />
        <el-table-column prop="personName" label="姓名" min-width="140" />
        <el-table-column prop="examDate" label="体检日期" width="140" />
        <el-table-column prop="analysisType" label="分析类型" width="140" />
        <el-table-column prop="status" label="状态" width="120" />
        <el-table-column prop="finishedAt" label="完成时间" width="180" />
        <el-table-column label="操作" width="200">
          <template #default="{ row }">
            <el-button type="primary" link @click="viewResult(row)">
              查看报告
            </el-button>
            <el-button type="primary" link @click="downloadResult(row)">
              下载（预留）
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-drawer
      v-model="detailVisible"
      title="详细报告"
      size="50%"
    >
      <div v-if="currentResult">
        <p><strong>任务ID：</strong>{{ currentResult.id }}</p>
        <p><strong>姓名：</strong>{{ currentResult.personName }}</p>
        <p><strong>体检日期：</strong>{{ currentResult.examDate }}</p>
        <p><strong>分析类型：</strong>{{ currentResult.analysisType }}</p>
        <p><strong>状态：</strong>{{ currentResult.status }}</p>
        <el-divider />
        <p>这里将展示该次体检的详细指标、趋势图和健康建议等内容（待后端接入）。</p>
      </div>
      <div v-else>
        暂无数据
      </div>
    </el-drawer>
  </div>
</template>

<script>
export default {
  name: 'ResultsPage',
  data() {
    return {
      results: [],
      detailVisible: false,
      currentResult: null
    }
  },
  created() {
    // 预留：后端接入后在此请求分析结果列表
    // e.g. apiAnalysis.fetchResults().then(res => { this.results = res.data })
  },
  methods: {
    viewResult(row) {
      this.currentResult = row
      this.detailVisible = true
    },
    downloadResult(row) {
      // 预留：调用下载接口
      this.$message.info(`下载接口将在后端接入后实现（任务ID: ${row.id}）`)
    }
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

.section-card {
  margin-top: 4px;
}
</style>

