from __future__ import annotations

import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.core.database import Base, SessionLocal, engine  # noqa: E402
from app.models.composite_rule import CompositeRule  # noqa: E402


def upsert_composite_rule(db, payload: dict) -> None:
    rule_code = payload["rule_code"]
    version = payload.get("version", 1)
    exists = (
        db.query(CompositeRule)
        .filter(
            CompositeRule.rule_code == rule_code,
            CompositeRule.version == version,
        )
        .first()
    )
    if exists:
        # 已存在相同编码和版本，跳过
        return

    db.add(CompositeRule(**payload))


def main() -> None:
    # 确保表结构存在
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        now = datetime.utcnow()

        rules = [
            {
                "rule_code": "METABOLIC_RISK",
                "rule_name": "代谢综合征风险（BMI+血压+空腹血糖）",
                "logic": "AND",
                "score_strategy": "avg",
                # 依赖：BMI 超重/肥胖、收缩压升高、空腹血糖动态偏高
                "children": [
                    "BMI_OVERWEIGHT",
                    "BP_HIGH_SBP",
                    "GLU_DYNAMIC_HIGH",
                ],
                "version": 1,
                "status": "active",
                "effective_start": now,
                "effective_end": None,
            },
            {
                "rule_code": "CARDIO_RISK",
                "rule_name": "心血管事件风险（血压或血糖异常）",
                "logic": "OR",
                "score_strategy": "max",
                # 任一子规则异常即认为存在心血管风险，采用最大分值作为该组合规则得分
                "children": [
                    "BP_HIGH_SBP",
                    "GLU_DYNAMIC_HIGH",
                ],
                "version": 1,
                "status": "active",
                "effective_start": now,
                "effective_end": None,
            },
            {
                "rule_code": "LIVER_RISK",
                "rule_name": "肝脏风险（乙肝或脂肪肝）",
                "logic": "OR",
                "score_strategy": "avg",
                # 乙肝表面抗原阳性 或 彩超提示脂肪肝 之一命中即认为有肝脏风险
                "children": [
                    "HBsAg_POSITIVE",
                    "US_FATTY_LIVER",
                ],
                "version": 1,
                "status": "active",
                "effective_start": now,
                "effective_end": None,
            },
        ]

        for r in rules:
            upsert_composite_rule(db, r)

        db.commit()
        print(f"Composite seed completed. Insert attempted: {len(rules)} rules")
    finally:
        db.close()


if __name__ == "__main__":
    main()

