import os
from pathlib import Path

from dotenv import load_dotenv


# 优先加载仓库根目录的 .env（兼容从 backend/ 目录启动 uvicorn）
_repo_root_env = Path(__file__).resolve().parents[3] / ".env"
load_dotenv(dotenv_path=_repo_root_env, override=False)
load_dotenv(override=False)


class Settings:
    """全局配置。后续可扩展更多设置。"""

    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg2://user:password@localhost:5432/medical_rules",
    )


settings = Settings()

