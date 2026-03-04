import os

from dotenv import load_dotenv


load_dotenv()


class Settings:
    """全局配置。后续可扩展更多设置。"""

    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg2://user:password@localhost:5432/medical_rules",
    )


settings = Settings()

