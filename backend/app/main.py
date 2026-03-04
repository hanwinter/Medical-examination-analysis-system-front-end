from fastapi import FastAPI

from app.api.analysis_api import router as analysis_router
from app.core.database import Base, engine


def create_app() -> FastAPI:
    # 创建数据库表（开发阶段可以直接使用，生产建议用迁移工具）
    Base.metadata.create_all(bind=engine)

    app = FastAPI(title="Medical Examination Rule Engine")
    app.include_router(analysis_router)

    @app.get("/")
    def root():
        return {"message": "Medical Rule Engine Running"}

    return app


app = create_app()

