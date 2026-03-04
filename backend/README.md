# 后端服务（Python FastAPI）概览

本目录包含体检数据医学规则引擎后端，实现前端可配置的单一规则、组合规则，并提供统一分析接口。

## 快速启动（开发环境）

1. 创建并激活虚拟环境（可选但推荐）。
2. 安装依赖：

```bash
pip install -r backend/requirements.txt
```

3. 设置数据库连接（PostgreSQL），例如在项目根目录创建 `.env`：

```bash
DATABASE_URL=postgresql+psycopg2://user:password@localhost:5432/medical_rules
```

4. 启动 FastAPI 服务：

```bash
uvicorn app.main:app --reload
```

默认监听 `http://127.0.0.1:8000`，前端可通过 `http://127.0.0.1:8000/api/analyze` 调用分析接口。

> 当前仅实现基础规则引擎骨架与分析接口，规则增删改管理 API、缓存、团检批量分析等可在此基础上逐步扩展。

