from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.analysis_api import router as analysis_router
from app.api.composite_rule_api import router as composite_rule_router
from app.api.single_rule_api import router as single_rule_router
from app.core.database import Base, engine


def create_app() -> FastAPI:
    # 创建数据库表（开发阶段可以直接使用，生产建议用迁移工具）
    Base.metadata.create_all(bind=engine)

    app = FastAPI(title="Medical Examination Rule Engine")

    # 前端本地开发 CORS 配置（按需调整域名/端口）
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:8080",
            "http://127.0.0.1:8080",
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(analysis_router)
    app.include_router(single_rule_router)
    app.include_router(composite_rule_router)

    @app.get("/")
    def root():
        return {"message": "Medical Rule Engine Running"}

    return app


app = create_app()

