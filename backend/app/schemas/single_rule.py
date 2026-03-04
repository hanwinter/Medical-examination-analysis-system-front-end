from datetime import datetime
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, ConfigDict, Field


class RuleLevel(BaseModel):
    """单条分级规则配置，condition 为通用条件 JSON。"""

    level: str = Field(..., description="等级代码，如 normal / high")
    score: float = Field(..., description="该等级对应分值")
    suggestion: Optional[str] = Field(None, description="该等级下的建议文案")
    condition: Dict[str, Any] = Field(
        ..., description="条件表达式 JSON，由前端配置（字段、运算符、阈值等）"
    )


class SingleRuleBase(BaseModel):
    rule_code: str
    rule_name: str
    metric_code: str
    data_type: str
    weight: float = 1.0
    version: int = 1
    status: str = "active"
    effective_start: Optional[datetime] = None
    effective_end: Optional[datetime] = None
    levels_json: List[RuleLevel]


class SingleRuleCreate(SingleRuleBase):
    pass


class SingleRuleUpdate(BaseModel):
    rule_name: Optional[str] = None
    metric_code: Optional[str] = None
    data_type: Optional[str] = None
    weight: Optional[float] = None
    status: Optional[str] = None
    effective_start: Optional[datetime] = None
    effective_end: Optional[datetime] = None
    levels_json: Optional[List[RuleLevel]] = None


class SingleRuleOut(SingleRuleBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

