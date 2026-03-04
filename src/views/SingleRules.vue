<template>
  <div class="page">
    <h2 class="page-title">单一规则配置</h2>

    <el-card shadow="never" class="section-card">
      <div class="toolbar">
        <el-button type="primary" @click="openCreateDialog">
          新增规则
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
        <el-table-column prop="rule_code" label="规则编码" width="140" />
        <el-table-column prop="rule_name" label="规则名称" min-width="160" />
        <el-table-column prop="metric_code" label="指标代码" width="120" />
        <el-table-column prop="data_type" label="数据类型" width="120" />
        <el-table-column prop="weight" label="权重" width="80" />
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
      :title="dialogMode === 'create' ? '新增单一规则' : '编辑单一规则'"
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
            placeholder="例如：BP_HIGH"
          />
        </el-form-item>
        <el-form-item label="规则名称" prop="rule_name">
          <el-input v-model="form.rule_name" placeholder="例如：血压风险评估" />
        </el-form-item>
        <el-form-item label="指标代码" prop="metric_code">
          <el-input v-model="form.metric_code" placeholder="例如：sbp, dbp, bmi 等" />
        </el-form-item>
        <el-form-item label="数据类型" prop="data_type">
          <el-select v-model="form.data_type" placeholder="选择数据类型">
            <el-option label="数值型 (numeric)" value="numeric" />
            <el-option label="阴阳型 (boolean)" value="boolean" />
            <el-option label="文本关键字 (text)" value="text" />
            <el-option label="百分位 (percentile)" value="percentile" />
            <el-option label="动态阈值 (dynamic)" value="dynamic" />
          </el-select>
        </el-form-item>
        <el-form-item label="权重" prop="weight">
          <el-input-number v-model="form.weight" :min="0" :max="100" :step="1" />
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-select v-model="form.status">
            <el-option label="启用" value="active" />
            <el-option label="停用" value="inactive" />
          </el-select>
        </el-form-item>
        <el-form-item label="分级配置" prop="levels">
          <div class="levels">
            <div class="levels-toolbar">
              <el-button size="small" @click="addLevel">
                添加分级
              </el-button>
              <el-text type="info" size="small">
                提示：按顺序匹配，命中第一条即返回该分级结果。
              </el-text>
            </div>

            <el-empty v-if="form.levels.length === 0" description="请先添加至少一个分级" />

            <el-collapse v-else accordion>
              <el-collapse-item
                v-for="(lv, lvIndex) in form.levels"
                :key="lvIndex"
                :name="String(lvIndex)"
              >
                <template #title>
                  <span class="level-title">
                    {{ lv.level || '未命名分级' }}（score: {{ lv.score ?? '-' }}）
                  </span>
                </template>

                <div class="level-card">
                  <div class="level-actions">
                    <el-button type="danger" link @click="removeLevel(lvIndex)">
                      删除该分级
                    </el-button>
                  </div>

                  <el-form-item label="分级标识">
                    <el-input v-model="lv.level" placeholder="例如：high / obese / positive" />
                  </el-form-item>

                  <el-form-item label="分值">
                    <el-input-number v-model="lv.score" :min="0" :max="1000" :step="1" />
                  </el-form-item>

                  <el-form-item label="建议">
                    <el-input v-model="lv.suggestion" placeholder="可选：面向用户的建议文案" />
                  </el-form-item>

                  <el-form-item label="条件类型">
                    <el-radio-group v-model="lv._mode">
                      <el-radio-button label="simple">单条件</el-radio-button>
                      <el-radio-button label="group">组合条件（AND/OR）</el-radio-button>
                    </el-radio-group>
                  </el-form-item>

                  <!-- 单条件 -->
                  <div v-if="lv._mode === 'simple'" class="condition-block">
                    <el-row :gutter="12">
                      <el-col :span="8">
                        <el-form-item label="字段" label-width="60px">
                          <el-input v-model="lv.condition.field" placeholder="例如：sbp / bmi / ultrasound" />
                        </el-form-item>
                      </el-col>
                      <el-col :span="6">
                        <el-form-item label="运算" label-width="60px">
                          <el-select v-model="lv.condition.operator" placeholder="选择">
                            <el-option label=">=" value=">=" />
                            <el-option label="<=" value="<=" />
                            <el-option label=">" value=">" />
                            <el-option label="<" value="<" />
                            <el-option label="==" value="==" />
                            <el-option label="!=" value="!=" />
                            <el-option label="between（区间）" value="between" />
                            <el-option label="contains（包含关键字）" value="contains" />
                            <el-option label="not_contains（不包含）" value="not_contains" />
                            <el-option label="percentile（百分位）" value="percentile" />
                            <el-option label="dynamic（动态阈值）" value="dynamic" />
                          </el-select>
                        </el-form-item>
                      </el-col>
                      <el-col :span="10">
                        <el-form-item label="参数" label-width="60px">
                          <template v-if="isBetween(lv.condition.operator)">
                            <div class="inline-2">
                              <el-input-number v-model="lv.condition.min" :step="0.1" />
                              <span class="inline-sep">~</span>
                              <el-input-number v-model="lv.condition.max" :step="0.1" />
                            </div>
                          </template>
                          <template v-else-if="isPercentile(lv.condition.operator)">
                            <el-input-number v-model="lv.condition.percentile" :min="0" :max="100" :step="1" />
                          </template>
                          <template v-else-if="isDynamic(lv.condition.operator)">
                            <el-text type="info" size="small">
                              动态阈值：按性别/年龄段配置阈值（value >= threshold）。
                            </el-text>
                          </template>
                          <template v-else>
                            <el-input v-model="lv.condition.value" placeholder="数值/文本均可" />
                          </template>
                        </el-form-item>
                      </el-col>
                    </el-row>

                    <div v-if="isDynamic(lv.condition.operator)" class="dynamic-editor">
                      <div class="dynamic-toolbar">
                        <el-button size="small" @click="addDynamicRow(lv.condition)">
                          添加年龄段阈值
                        </el-button>
                      </div>
                      <el-table
                        :data="lv.condition._dynamicRows"
                        size="small"
                        border
                      >
                        <el-table-column prop="gender" label="性别" width="90">
                          <template #default="{ row }">
                            <el-select v-model="row.gender" size="small" style="width: 80px">
                              <el-option label="male" value="male" />
                              <el-option label="female" value="female" />
                            </el-select>
                          </template>
                        </el-table-column>
                        <el-table-column label="年龄段" width="220">
                          <template #default="{ row }">
                            <div class="inline-2">
                              <el-input-number v-model="row.minAge" size="small" :min="0" :max="200" />
                              <span class="inline-sep">-</span>
                              <el-input-number v-model="row.maxAge" size="small" :min="0" :max="200" />
                            </div>
                          </template>
                        </el-table-column>
                        <el-table-column label="阈值" min-width="120">
                          <template #default="{ row }">
                            <el-input-number v-model="row.threshold" size="small" :step="0.1" />
                          </template>
                        </el-table-column>
                        <el-table-column label="操作" width="80">
                          <template #default="{ $index }">
                            <el-button type="danger" link size="small" @click="removeDynamicRow(lv.condition, $index)">
                              删除
                            </el-button>
                          </template>
                        </el-table-column>
                      </el-table>
                    </div>
                  </div>

                  <!-- 组合条件 -->
                  <div v-else class="condition-block">
                    <div class="group-head">
                      <el-select v-model="lv.condition.logic" style="width: 120px">
                        <el-option label="AND" value="AND" />
                        <el-option label="OR" value="OR" />
                      </el-select>
                      <el-button size="small" @click="addGroupCondition(lv)">
                        添加子条件
                      </el-button>
                    </div>

                    <el-empty
                      v-if="!lv.condition.conditions || lv.condition.conditions.length === 0"
                      description="请添加至少一个子条件"
                    />

                    <div
                      v-for="(c, cIndex) in lv.condition.conditions"
                      :key="cIndex"
                      class="group-cond"
                    >
                      <el-row :gutter="12">
                        <el-col :span="7">
                          <el-input v-model="c.field" placeholder="字段" />
                        </el-col>
                        <el-col :span="7">
                          <el-select v-model="c.operator" placeholder="运算">
                            <el-option label=">=" value=">=" />
                            <el-option label="<=" value="<=" />
                            <el-option label=">" value=">" />
                            <el-option label="<" value="<" />
                            <el-option label="==" value="==" />
                            <el-option label="!=" value="!=" />
                            <el-option label="between" value="between" />
                            <el-option label="contains" value="contains" />
                            <el-option label="not_contains" value="not_contains" />
                          </el-select>
                        </el-col>
                        <el-col :span="8">
                          <template v-if="isBetween(c.operator)">
                            <div class="inline-2">
                              <el-input-number v-model="c.min" :step="0.1" />
                              <span class="inline-sep">~</span>
                              <el-input-number v-model="c.max" :step="0.1" />
                            </div>
                          </template>
                          <template v-else>
                            <el-input v-model="c.value" placeholder="值" />
                          </template>
                        </el-col>
                        <el-col :span="2" class="group-cond-actions">
                          <el-button type="danger" link @click="removeGroupCondition(lv, cIndex)">
                            删
                          </el-button>
                        </el-col>
                      </el-row>
                    </div>
                  </div>
                </div>
              </el-collapse-item>
            </el-collapse>
          </div>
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
  fetchSingleRules,
  createSingleRule,
  updateSingleRule,
  deleteSingleRule
} from '../api/singleRules'

export default {
  name: 'SingleRulesPage',
  data() {
    return {
      loading: false,
      saving: false,
      rules: [],
      dialogVisible: false,
      dialogMode: 'create',
      form: {
        id: null,
        rule_code: '',
        rule_name: '',
        metric_code: '',
        data_type: 'numeric',
        weight: 1,
        status: 'active',
        levels: []
      },
      rulesDef: {
        rule_code: [{ required: true, message: '请输入规则编码', trigger: 'blur' }],
        rule_name: [{ required: true, message: '请输入规则名称', trigger: 'blur' }],
        metric_code: [{ required: true, message: '请输入指标代码', trigger: 'blur' }],
        data_type: [{ required: true, message: '请选择数据类型', trigger: 'change' }]
      }
    }
  },
  created() {
    this.loadRules()
  },
  methods: {
    async loadRules() {
      try {
        this.loading = true
        const res = await fetchSingleRules()
        this.rules = res.data || []
      } catch (err) {
        console.error(err)
        this.$message.error('加载规则列表失败')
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
        metric_code: '',
        data_type: 'numeric',
        weight: 1,
        status: 'active',
        levels: []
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
        metric_code: row.metric_code,
        data_type: row.data_type,
        weight: Number(row.weight || 1),
        status: row.status,
        levels: this.normalizeLevels(row.levels_json)
      }
      this.$nextTick(() => {
        this.$refs.formRef && this.$refs.formRef.clearValidate()
      })
    },
    normalizeLevels(levels) {
      const list = Array.isArray(levels) ? levels : []
      return list.map((lv) => {
        const condition = lv && lv.condition ? { ...lv.condition } : { field: '', operator: '>=', value: '' }
        const isGroup = condition && typeof condition === 'object' && 'logic' in condition
        const mode = isGroup ? 'group' : 'simple'

        // dynamic 编辑器：把 dynamic_threshold 展开成行，方便可视化编辑
        if (mode === 'simple' && condition.operator === 'dynamic') {
          condition._dynamicRows = this.dynamicMapToRows(condition.dynamic_threshold)
        }

        if (mode === 'group' && !Array.isArray(condition.conditions)) {
          condition.conditions = []
        }

        return {
          level: lv.level || '',
          score: lv.score ?? 0,
          suggestion: lv.suggestion || '',
          condition,
          _mode: mode
        }
      })
    },
    addLevel() {
      this.form.levels.push({
        level: '',
        score: 0,
        suggestion: '',
        _mode: 'simple',
        condition: {
          field: '',
          operator: '>=',
          value: ''
        }
      })
    },
    removeLevel(index) {
      this.form.levels.splice(index, 1)
    },
    isBetween(op) {
      return op === 'between'
    },
    isPercentile(op) {
      return op === 'percentile'
    },
    isDynamic(op) {
      return op === 'dynamic'
    },
    addGroupCondition(lv) {
      if (!lv.condition || typeof lv.condition !== 'object') {
        lv.condition = { logic: 'AND', conditions: [] }
      }
      if (!Array.isArray(lv.condition.conditions)) {
        lv.condition.conditions = []
      }
      lv.condition.conditions.push({
        field: '',
        operator: '>=',
        value: ''
      })
    },
    removeGroupCondition(lv, index) {
      lv.condition.conditions.splice(index, 1)
    },
    addDynamicRow(condition) {
      if (!Array.isArray(condition._dynamicRows)) {
        condition._dynamicRows = []
      }
      condition._dynamicRows.push({
        gender: 'male',
        minAge: 40,
        maxAge: 59,
        threshold: 6.3
      })
    },
    removeDynamicRow(condition, index) {
      condition._dynamicRows.splice(index, 1)
    },
    dynamicMapToRows(dynamicThreshold) {
      const rows = []
      const map = dynamicThreshold && typeof dynamicThreshold === 'object' ? dynamicThreshold : {}
      for (const gender of Object.keys(map)) {
        const ranges = map[gender] || {}
        for (const ageRange of Object.keys(ranges)) {
          const threshold = ranges[ageRange]
          const parts = String(ageRange).split('-')
          const minAge = Number(parts[0])
          const maxAge = Number(parts[1])
          rows.push({ gender, minAge, maxAge, threshold })
        }
      }
      return rows
    },
    dynamicRowsToMap(rows) {
      const map = { male: {}, female: {} }
      ;(rows || []).forEach((r) => {
        if (!r || !r.gender) return
        const minAge = Number(r.minAge)
        const maxAge = Number(r.maxAge)
        const threshold = Number(r.threshold)
        if (Number.isNaN(minAge) || Number.isNaN(maxAge) || Number.isNaN(threshold)) return
        const key = `${minAge}-${maxAge}`
        if (!map[r.gender]) map[r.gender] = {}
        map[r.gender][key] = threshold
      })
      // 清理空对象，保持 payload 更干净
      if (Object.keys(map.male).length === 0) delete map.male
      if (Object.keys(map.female).length === 0) delete map.female
      return map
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
        if (!Array.isArray(this.form.levels) || this.form.levels.length === 0) {
          this.$message.error('请至少添加一个分级')
          return
        }

        // 组装 levels_json（去掉前端辅助字段）
        const levels = this.form.levels.map((lv) => {
          const out = {
            level: lv.level,
            score: lv.score,
            suggestion: lv.suggestion || null,
            condition: lv.condition
          }

          // dynamic：把可视化编辑的行转换成 dynamic_threshold
          if (out.condition && out.condition.operator === 'dynamic') {
            out.condition = {
              field: out.condition.field,
              operator: 'dynamic',
              dynamic_threshold: this.dynamicRowsToMap(out.condition._dynamicRows)
            }
          }

          // 清理 simple condition 的冗余字段
          if (out.condition && !('logic' in out.condition)) {
            const op = out.condition.operator
            if (op === 'between') {
              out.condition = {
                field: out.condition.field,
                operator: 'between',
                min: out.condition.min,
                max: out.condition.max
              }
            } else if (op === 'percentile') {
              out.condition = {
                field: out.condition.field,
                operator: 'percentile',
                percentile: out.condition.percentile
              }
            } else if (op !== 'dynamic') {
              out.condition = {
                field: out.condition.field,
                operator: op,
                value: out.condition.value
              }
            }
          }

          return out
        })

        const payload = {
          rule_code: this.form.rule_code,
          rule_name: this.form.rule_name,
          metric_code: this.form.metric_code,
          data_type: this.form.data_type,
          weight: this.form.weight,
          status: this.form.status,
          levels_json: levels
        }

        this.saving = true
        try {
          if (this.dialogMode === 'create') {
            await createSingleRule(payload)
            this.$message.success('创建规则成功')
          } else {
            await updateSingleRule(this.form.id, payload)
            this.$message.success('更新规则成功')
          }
          this.dialogVisible = false
          this.loadRules()
        } catch (err) {
          console.error(err)
          this.$message.error('保存规则失败')
        } finally {
          this.saving = false
        }
      })
    },
    async handleDelete(row) {
      try {
        await this.$confirm(`确认删除规则「${row.rule_name}」吗？`, '提示', {
          type: 'warning'
        })
      } catch {
        return
      }
      try {
        await deleteSingleRule(row.id)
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

.levels {
  width: 100%;
}

.levels-toolbar {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 8px;
}

.level-title {
  font-weight: 600;
}

.level-card {
  padding: 8px 8px 4px;
  background: #fafafa;
  border: 1px solid #ebeef5;
  border-radius: 6px;
}

.level-actions {
  display: flex;
  justify-content: flex-end;
  margin-bottom: 6px;
}

.condition-block {
  margin-top: 6px;
  padding: 10px;
  background: #fff;
  border: 1px dashed #dcdfe6;
  border-radius: 6px;
}

.inline-2 {
  display: inline-flex;
  align-items: center;
  gap: 8px;
}

.inline-sep {
  color: #909399;
}

.group-head {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 10px;
}

.group-cond {
  margin-bottom: 10px;
}

.group-cond-actions {
  display: flex;
  align-items: center;
}

.dynamic-editor {
  margin-top: 8px;
}

.dynamic-toolbar {
  margin-bottom: 8px;
}
</style>

