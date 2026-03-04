from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.models.composite_rule import CompositeRule
from app.schemas.composite_rule import (
    CompositeRuleCreate,
    CompositeRuleOut,
    CompositeRuleUpdate,
)


router = APIRouter(prefix="/api/composite-rules", tags=["composite-rules"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=List[CompositeRuleOut])
def list_composite_rules(db: Session = Depends(get_db)):
    """获取所有组合规则（后续可加分页/筛选）。"""
    return db.query(CompositeRule).order_by(CompositeRule.id.desc()).all()


@router.get("/{rule_id}", response_model=CompositeRuleOut)
def get_composite_rule(rule_id: int, db: Session = Depends(get_db)):
    rule = db.get(CompositeRule, rule_id)
    if not rule:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="规则不存在")
    return rule


@router.post("/", response_model=CompositeRuleOut, status_code=status.HTTP_201_CREATED)
def create_composite_rule(payload: CompositeRuleCreate, db: Session = Depends(get_db)):
    exists = (
        db.query(CompositeRule)
        .filter(
            CompositeRule.rule_code == payload.rule_code,
            CompositeRule.version == payload.version,
        )
        .first()
    )
    if exists:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="相同编码和版本的规则已存在",
        )

    rule = CompositeRule(**payload.model_dump())
    db.add(rule)
    db.commit()
    db.refresh(rule)
    return rule


@router.put("/{rule_id}", response_model=CompositeRuleOut)
def update_composite_rule(
    rule_id: int, payload: CompositeRuleUpdate, db: Session = Depends(get_db)
):
    rule = db.get(CompositeRule, rule_id)
    if not rule:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="规则不存在")

    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(rule, field, value)

    db.commit()
    db.refresh(rule)
    return rule


@router.delete("/{rule_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_composite_rule(rule_id: int, db: Session = Depends(get_db)):
    rule = db.get(CompositeRule, rule_id)
    if not rule:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="规则不存在")

    db.delete(rule)
    db.commit()
    return None

