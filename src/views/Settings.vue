<template>
  <div class="page">
    <h2 class="page-title">系统设置</h2>

    <el-card shadow="never" class="section-card">
      <p>这里可以配置后端地址、权限控制等系统级参数。</p>
      <el-form
        :model="form"
        label-width="140px"
        class="settings-form"
      >
        <el-form-item label="后端 API 基础地址">
          <el-input v-model="form.apiBaseUrl" placeholder="例如：http://localhost:8000/api" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="saveSettings">
            保存（预留）
          </el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script>
export default {
  name: 'SettingsPage',
  data() {
    return {
      form: {
        apiBaseUrl: ''
      }
    }
  },
  created() {
    // 预留：从本地存储或后端拉取当前配置
  },
  methods: {
    saveSettings() {
      // 预留：保存到本地或提交给后端
      this.$message.success('设置保存逻辑将在后端接入后实现')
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

.settings-form {
  max-width: 520px;
}
</style>

