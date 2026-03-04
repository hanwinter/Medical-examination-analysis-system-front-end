<template>
  <div class="page">
    <h2 class="page-title">组合规则配置</h2>

    <el-card shadow="never" class="section-card">
      <div class="toolbar">
        <el-button type="primary" @click="openCreateDialog">
          新增组合规则
        </el-button>
        <el-button :loading="loading" @click="loadRules">
          刷新
        </el-button>
      </div>

      <el-table
        v-loading="loading"
        :data="rules"
        border
        style="width: 100%"
      >
        <el-table-column prop="rule_code" label="规则编码" width="160" />
        <el-table-column prop="rule_name" label="规则名称" min-width="180" />
        <el-table-column prop="logic" label="逻辑" width="90" />
        <el-table-column prop="score_strategy" label="汇总策略" width="110" />
        <el-table-column label="子规则数" width="100">
          <template #default="{ row }">
            {{ Array.isArray(row.children) ? row.children.length : 0 }}
          </template>
        </el-table-column>
        <el-table-column prop="version" label="版本" width="80" />
        <el-table-column prop="status" label="状态" width="90" />
        <el-table-column prop="created_at" label="创建时间" min-width="180">
          <template #default="{ row }">
            {{ formatDate(row.created_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="openEditDialog(row)">
              编辑
            </el-button>
            <el-button type="danger" link @click="handleDelete(row)">
              删除
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog
      v-model="dialogVisible"
      :title="dialogMode === 'create' ? '新增组合规则' : '编辑组合规则'"
      width="720px"
      destroy-on-close
    >
      <el-form
        ref="formRef"
        :model="form"
        :rules="rulesDef"
        label-width="120px"
      >
        <el-form-item label="规则编码" prop="rule_code">
          <el-input
            v-model="form.rule_code"
            :disabled="dialogMode === 'edit'"
            placeholder="例如：METABOLIC_RISK"
          />
        </el-form-item>
        <el-form-item label="规则名称" prop="rule_name">
          <el-input v-model="form.rule_name" placeholder="例如：代谢综合征风险" />
        </el-form-item>
        <el-form-item label="组合逻辑" prop="logic">
          <el-select v-model="form.logic" placeholder="选择 AND/OR">
            <el-option label="AND" value="AND" />
            <el-option label="OR" value="OR" />
          </el-select>
        </el-form-item>
        <el-form-item label="分数汇总" prop="score_strategy">
          <el-select v-model="form.score_strategy" placeholder="选择汇总策略">
            <el-option label="avg（平均）" value="avg" />
            <el-option label="sum（求和）" value="sum" />
            <el-option label="max（最大）" value="max" />
          </el-select>
        </el-form-item>

        <el-form-item label="子规则（children）" prop="children">
          <el-select
            v-model="form.children"
            multiple
            filterable
            collapse-tags
            collapse-tags-tooltip
            placeholder="从单一规则中选择子规则编码"
            style="width: 100%"
          >
            <el-option
              v-for="opt in singleRuleOptions"
              :key="opt.rule_code"
              :label="`${opt.rule_code} - ${opt.rule_name}`"
              :value="opt.rule_code"
            />
          </el-select>
          <div class="hint">
            说明：组合规则不直接判断体检字段，而是组合多个单一规则的执行结果（按 rule_code）。
          </div>
        </el-form-item>

        <el-form-item label="状态" prop="status">
          <el-select v-model="form.status">
            <el-option label="启用" value="active" />
            <el-option label="停用" value="inactive" />
          </el-select>
        </el-form-item>

        <el-form-item label="版本" prop="version">
          <el-input-number v-model="form.version" :min="1" :max="9999" :step="1" />
        </el-form-item>
      </el-form>

      <template #footer>
        <el-button @click="dialogVisible = false">取 消</el-button>
        <el-button type="primary" :loading="saving" @click="handleSave">
          保 存
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script>
import {
  fetchCompositeRules,
  createCompositeRule,
  updateCompositeRule,
  deleteCompositeRule
} from '../api/compositeRules'

import { fetchSingleRules } from '../api/singleRules'

export default {
  name: 'CompositeRulesPage',
  data() {
    return {
      loading: false,
      saving: false,
      rules: [],
      singleRuleOptions: [],
      dialogVisible: false,
      dialogMode: 'create',
      form: {
        id: null,
        rule_code: '',
        rule_name: '',
        logic: 'AND',
        score_strategy: 'avg',
        children: [],
        status: 'active',
        version: 1
      },
      rulesDef: {
        rule_code: [{ required: true, message: '请输入规则编码', trigger: 'blur' }],
        rule_name: [{ required: true, message: '请输入规则名称', trigger: 'blur' }],
        logic: [{ required: true, message: '请选择组合逻辑', trigger: 'change' }],
        score_strategy: [{ required: true, message: '请选择分数汇总策略', trigger: 'change' }],
        children: [{ required: true, message: '请至少选择一个子规则', trigger: 'change' }]
      }
    }
  },
  created() {
    this.loadSingleRuleOptions()
    this.loadRules()
  },
  methods: {
    async loadSingleRuleOptions() {
      try {
        const res = await fetchSingleRules()
        this.singleRuleOptions = res.data || []
      } catch (err) {
        console.error(err)
        this.singleRuleOptions = []
      }
    },
    async loadRules() {
      try {
        this.loading = true
        const res = await fetchCompositeRules()
        this.rules = res.data || []
      } catch (err) {
        console.error(err)
        this.$message.error('加载组合规则列表失败')
      } finally {
        this.loading = false
      }
    },
    openCreateDialog() {
      this.dialogMode = 'create'
      this.dialogVisible = true
      this.form = {
        id: null,
        rule_code: '',
        rule_name: '',
        logic: 'AND',
        score_strategy: 'avg',
        children: [],
        status: 'active',
        version: 1
      }
      this.$nextTick(() => {
        this.$refs.formRef && this.$refs.formRef.clearValidate()
      })
    },
    openEditDialog(row) {
      this.dialogMode = 'edit'
      this.dialogVisible = true
      this.form = {
        id: row.id,
        rule_code: row.rule_code,
        rule_name: row.rule_name,
        logic: row.logic || 'AND',
        score_strategy: row.score_strategy || 'avg',
        children: Array.isArray(row.children) ? row.children : [],
        status: row.status || 'active',
        version: row.version || 1
      }
      this.$nextTick(() => {
        this.$refs.formRef && this.$refs.formRef.clearValidate()
      })
    },
    formatDate(value) {
      if (!value) return ''
      const d = new Date(value)
      if (Number.isNaN(d.getTime())) return String(value)
      return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(
        d.getDate()
      ).padStart(2, '0')} ${String(d.getHours()).padStart(2, '0')}:${String(
        d.getMinutes()
      ).padStart(2, '0')}`
    },
    handleSave() {
      this.$refs.formRef.validate(async (valid) => {
        if (!valid) return

        const payload = {
          rule_code: this.form.rule_code,
          rule_name: this.form.rule_name,
          logic: this.form.logic,
          score_strategy: this.form.score_strategy,
          children: this.form.children,
          status: this.form.status,
          version: this.form.version
        }

        this.saving = true
        try {
          if (this.dialogMode === 'create') {
            await createCompositeRule(payload)
            this.$message.success('创建组合规则成功')
          } else {
            await updateCompositeRule(this.form.id, payload)
            this.$message.success('更新组合规则成功')
          }
          this.dialogVisible = false
          this.loadRules()
        } catch (err) {
          console.error(err)
          this.$message.error('保存组合规则失败')
        } finally {
          this.saving = false
        }
      })
    },
    async handleDelete(row) {
      try {
        await this.$confirm(`确认删除组合规则「${row.rule_name}」吗？`, '提示', {
          type: 'warning'
        })
      } catch {
        return
      }
      try {
        await deleteCompositeRule(row.id)
        this.$message.success('删除成功')
        this.loadRules()
      } catch (err) {
        console.error(err)
        this.$message.error('删除失败')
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

.toolbar {
  margin-bottom: 12px;
  display: flex;
  gap: 8px;
}

.hint {
  margin-top: 6px;
  font-size: 12px;
  color: #909399;
}
</style>

