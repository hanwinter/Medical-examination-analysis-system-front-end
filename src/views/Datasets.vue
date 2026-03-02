<template>
  <div class="page">
    <h2 class="page-title">体检人员信息列表</h2>

    <el-card shadow="never" class="section-card">
      <div class="toolbar">
        <el-button type="primary" @click="onUploadClick">
          上传数据集（预留）
        </el-button>
        <el-input
          v-model="searchKeyword"
          placeholder="按姓名、ID 或体检日期搜索"
          clearable
          class="search-input"
        />
      </div>

      <el-table
        :data="filteredPeople"
        border
        style="width: 100%"
        :empty-text="'后端接入后，这里会展示真实体检人员列表'"
      >
        <el-table-column prop="name" label="姓名" min-width="140" />
        <el-table-column prop="examDate" label="体检日期" width="140" />
        <el-table-column prop="bloodPressure" label="血压" width="120" />
        <el-table-column prop="bloodSugar" label="血糖" width="120" />
        <el-table-column prop="riskLevel" label="风险等级" width="120" />
        <el-table-column label="操作" width="200">
          <template #default="{ row }">
            <el-button type="primary" link @click="viewDetail(row)">
              查看详情
            </el-button>
            <el-button type="primary" link @click="$router.push('/analysis')">
              健康分析
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-drawer
      v-model="detailVisible"
      title="体检人员详情"
      size="40%"
    >
      <div v-if="currentPerson">
        <p><strong>姓名：</strong>{{ currentPerson.name }}</p>
        <p><strong>体检日期：</strong>{{ currentPerson.examDate }}</p>
        <p><strong>血压：</strong>{{ currentPerson.bloodPressure }}</p>
        <p><strong>血糖：</strong>{{ currentPerson.bloodSugar }}</p>
        <p><strong>风险等级：</strong>{{ currentPerson.riskLevel }}</p>
        <el-divider />
        <p>这里将展示该次体检的详细指标与评价结果（待后端接入）。</p>
      </div>
      <div v-else>
        暂无数据
      </div>
    </el-drawer>
  </div>
</template>

<script>
export default {
  name: 'DatasetsPage',
  data() {
    return {
      searchKeyword: '',
      people: [],
      detailVisible: false,
      currentPerson: null
    }
  },
  computed: {
    filteredPeople() {
      if (!this.searchKeyword) return this.people
      const kw = this.searchKeyword.toLowerCase()
      return this.people.filter(
        p =>
          (p.name || '').toLowerCase().includes(kw) ||
          (p.id || '').toLowerCase().includes(kw) ||
          (p.examDate || '').toLowerCase().includes(kw)
      )
    }
  },
  created() {
    // 预留：后端接入后在此请求体检人员列表
    // e.g. apiPeople.fetchPeople().then(res => { this.people = res.data })
  },
  methods: {
    onUploadClick() {
      // 预留：这里可以导入体检数据，或跳转到导入页面
      this.$message.info('导入体检数据功能将在后端接入后启用')
    },
    viewDetail(row) {
      this.currentPerson = row
      this.detailVisible = true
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

.toolbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
  gap: 12px;
}

.search-input {
  max-width: 260px;
}
</style>

