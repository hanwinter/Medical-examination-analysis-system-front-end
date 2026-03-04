<template>
  <div id="app" class="app-shell">
    <header class="app-header">
      <div class="logo">Med Data Analysis</div>
      <div class="header-right">
        <span class="header-text">医学数据分析系统</span>
      </div>
    </header>
    <div class="app-body">
      <aside class="app-sidebar">
        <el-menu
          :default-active="activeMenu"
          class="el-menu-vertical-demo"
          router
          background-color="#001529"
          text-color="#ffffffb3"
          active-text-color="#40a9ff"
        >
          <el-menu-item index="/dashboard">
            <span>首页概览</span>
          </el-menu-item>
          <el-menu-item index="/datasets">
            <span>体检人员列表</span>
          </el-menu-item>
          <el-menu-item index="/analysis">
            <span>健康分析</span>
          </el-menu-item>
          <el-menu-item index="/results">
            <span>历史记录与报告</span>
          </el-menu-item>
          <el-menu-item index="/rules">
            <span>单一规则</span>
          </el-menu-item>
          <el-menu-item index="/composite-rules">
            <span>组合规则</span>
          </el-menu-item>
          <el-menu-item index="/settings">
            <span>用户设置</span>
          </el-menu-item>
        </el-menu>
      </aside>
      <main class="app-content">
        <router-view />
      </main>
    </div>
  </div>
</template>

<script>
export default {
  name: 'App',
  computed: {
    activeMenu() {
      return this.$route.path
    }
  }
}
</script>

<style>
#app {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'Noto Sans', sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  color: #1f2933;
}

.app-shell {
  height: 100vh;
  display: flex;
  flex-direction: column;
  background: #f5f7fa;
}

.app-header {
  height: 56px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 24px;
  background: #001529;
  color: #fff;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
}

.logo {
  font-weight: 600;
  letter-spacing: 0.5px;
}

.header-right {
  font-size: 14px;
  opacity: 0.85;
}

.app-body {
  flex: 1;
  display: flex;
  min-height: 0;
}

.app-sidebar {
  width: 220px;
  background: #001529;
}

.app-content {
  flex: 1;
  padding: 16px 20px;
  overflow: auto;
}
</style>
