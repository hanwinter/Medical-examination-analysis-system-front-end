from sqlalchemy import JSON, Column, DateTime, Integer, Numeric, String
from sqlalchemy.sql import func

from app.core.database import Base


class SingleRule(Base):
    """单一规则（原子规则），针对单一医学指标。"""

    __tablename__ = "single_rule"

    id = Column(Integer, primary_key=True, index=True)
    rule_code = Column(String(64), nullable=False, index=True)
    rule_name = Column(String(128), nullable=False)
    metric_code = Column(String(64), nullable=False)
    data_type = Column(String(32), nullable=False)  # numeric / boolean / text / percentile / dynamic 等
    weight = Column(Numeric(6, 2), nullable=False, default=1)
    version = Column(Integer, nullable=False, default=1)
    status = Column(String(16), nullable=False, default="active")  # active / inactive
    effective_start = Column(DateTime, nullable=True)
    effective_end = Column(DateTime, nullable=True)

    # levels_json 结构示例：
    # [
    #   {
    #     "level": "high",
    #     "score": 60,
    #     "condition": {...},
    #     "suggestion": "血糖偏高"
    #   },
    #   ...
    # ]
    levels_json = Column(JSON, nullable=False)

    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(
        DateTime, server_default=func.now(), onupdate=func.now(), nullable=False
    )

