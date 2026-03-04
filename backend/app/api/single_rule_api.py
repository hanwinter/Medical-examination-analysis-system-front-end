from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.models.single_rule import SingleRule
from app.schemas.single_rule import (
    SingleRuleCreate,
    SingleRuleOut,
    SingleRuleUpdate,
)


router = APIRouter(prefix="/api/single-rules", tags=["single-rules"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=List[SingleRuleOut])
def list_single_rules(db: Session = Depends(get_db)):
    """获取所有单一规则（后续可加分页/筛选）。"""
    return db.query(SingleRule).order_by(SingleRule.id.desc()).all()


@router.get("/{rule_id}", response_model=SingleRuleOut)
def get_single_rule(rule_id: int, db: Session = Depends(get_db)):
    rule = db.get(SingleRule, rule_id)
    if not rule:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="规则不存在")
    return rule


@router.post("/", response_model=SingleRuleOut, status_code=status.HTTP_201_CREATED)
def create_single_rule(payload: SingleRuleCreate, db: Session = Depends(get_db)):
    # 简单防重复：同 rule_code + version 不允许重复
    exists = (
        db.query(SingleRule)
        .filter(
            SingleRule.rule_code == payload.rule_code,
            SingleRule.version == payload.version,
        )
        .first()
    )
    if exists:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="相同编码和版本的规则已存在",
        )

    rule = SingleRule(**payload.model_dump())
    db.add(rule)
    db.commit()
    db.refresh(rule)
    return rule


@router.put("/{rule_id}", response_model=SingleRuleOut)
def update_single_rule(
    rule_id: int, payload: SingleRuleUpdate, db: Session = Depends(get_db)
):
    rule = db.get(SingleRule, rule_id)
    if not rule:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="规则不存在")

    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(rule, field, value)

    db.commit()
    db.refresh(rule)
    return rule


@router.delete("/{rule_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_single_rule(rule_id: int, db: Session = Depends(get_db)):
    rule = db.get(SingleRule, rule_id)
    if not rule:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="规则不存在")

    db.delete(rule)
    db.commit()
    return None

