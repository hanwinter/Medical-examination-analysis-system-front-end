<template>
  <div class="page">
    <h2 class="page-title">健康分析</h2>

    <el-card shadow="never" class="section-card">
      <el-form
        :model="form"
        label-width="120px"
        class="analysis-form"
      >
        <el-form-item label="选择体检人员">
          <el-select
            v-model="form.personId"
            placeholder="请选择体检人员"
          >
            <el-option
              v-for="p in peopleOptions"
              :key="p.id"
              :label="p.name"
              :value="p.id"
            />
          </el-select>
        </el-form-item>

        <el-form-item label="分析类型">
          <el-select
            v-model="form.analysisType"
            placeholder="请选择分析类型"
          >
            <el-option label="统计描述" value="descriptive" />
            <el-option label="回归分析" value="regression" />
            <el-option label="生存分析" value="survival" />
            <el-option label="机器学习建模" value="ml" />
          </el-select>
        </el-form-item>

        <el-form-item label="参数配置">
          <el-input
            v-model="form.parameters"
            type="textarea"
            :rows="4"
            placeholder="这里可以配置分析参数（例如时间范围、指标选择等，后端约定后再调整）"
          />
        </el-form-item>

        <el-form-item>
          <el-button type="primary" @click="runAnalysis">
            运行健康分析（预留）
          </el-button>
          <el-button @click="resetForm">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <el-card shadow="never" class="section-card">
      <template #header>
        <span>最近提交的健康分析任务</span>
      </template>
      <el-empty description="后端接入后，这里会展示任务队列及状态" />
    </el-card>
  </div>
</template>

<script>
export default {
  name: 'AnalysisPage',
  data() {
    return {
      peopleOptions: [],
      form: {
        personId: '',
        analysisType: '',
        parameters: ''
      }
    }
  },
  created() {
    // 预留：从后端获取可用体检人员列表
    // e.g. apiPeople.fetchPeople().then(res => { this.peopleOptions = res.data })
  },
  methods: {
    runAnalysis() {
      if (!this.form.personId || !this.form.analysisType) {
        this.$message.error('请选择体检人员和分析类型')
        return
      }
      // 预留：调用后端运行分析接口
      // e.g. apiAnalysis.runAnalysis(this.form).then(...)
      this.$message.info('健康分析任务提交接口将在后端接入后实现')
    },
    resetForm() {
      this.form = {
        personId: '',
        analysisType: '',
        parameters: ''
      }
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

.analysis-form {
  max-width: 640px;
}
</style>

