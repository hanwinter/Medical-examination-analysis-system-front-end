from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, ConfigDict, Field


class CompositeRuleBase(BaseModel):
    rule_code: str
    rule_name: str
    logic: str = Field("AND", description="AND / OR")
    score_strategy: str = Field("avg", description="sum / avg / max")
    children: List[str] = Field(default_factory=list, description="子规则编码列表")
    version: int = 1
    status: str = "active"
    effective_start: Optional[datetime] = None
    effective_end: Optional[datetime] = None


class CompositeRuleCreate(CompositeRuleBase):
    pass


class CompositeRuleUpdate(BaseModel):
    rule_name: Optional[str] = None
    logic: Optional[str] = None
    score_strategy: Optional[str] = None
    children: Optional[List[str]] = None
    version: Optional[int] = None
    status: Optional[str] = None
    effective_start: Optional[datetime] = None
    effective_end: Optional[datetime] = None


class CompositeRuleOut(CompositeRuleBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

