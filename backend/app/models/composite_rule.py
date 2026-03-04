from sqlalchemy import JSON, Column, DateTime, Integer, String
from sqlalchemy.sql import func

from app.core.database import Base


class CompositeRule(Base):
    """组合规则，用于组合多个单一规则（如代谢综合征风险等）。"""

    __tablename__ = "composite_rule"

    id = Column(Integer, primary_key=True, index=True)
    rule_code = Column(String(64), nullable=False, index=True)
    rule_name = Column(String(128), nullable=False)

    # AND / OR
    logic = Column(String(16), nullable=False, default="AND")

    # sum / avg / max
    score_strategy = Column(String(16), nullable=False, default="avg")

    # children 结构示例：["BMI_HIGH", "GLU_HIGH", "TG_HIGH"]
    children = Column(JSON, nullable=False)

    version = Column(Integer, nullable=False, default=1)
    status = Column(String(16), nullable=False, default="active")  # active / inactive
    effective_start = Column(DateTime, nullable=True)
    effective_end = Column(DateTime, nullable=True)

    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(
        DateTime, server_default=func.now(), onupdate=func.now(), nullable=False
    )

