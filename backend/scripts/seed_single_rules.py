from __future__ import annotations

import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.core.database import Base, SessionLocal, engine
from app.models.single_rule import SingleRule


def upsert_single_rule(db, payload: dict) -> None:
    rule_code = payload["rule_code"]
    version = payload.get("version", 1)
    exists = (
        db.query(SingleRule)
        .filter(SingleRule.rule_code == rule_code, SingleRule.version == version)
        .first()
    )
    if exists:
        # 避免重复插入：存在则跳过（也可在这里做更新）
        return

    db.add(SingleRule(**payload))


def main() -> None:
    # 确保表已创建
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        now = datetime.utcnow()

        rules = [
            {
                "rule_code": "BMI_OVERWEIGHT",
                "rule_name": "BMI 超重判断",
                "metric_code": "bmi",
                "data_type": "numeric",
                "weight": 1,
                "version": 1,
                "status": "active",
                "effective_start": now,
                "effective_end": None,
                "levels_json": [
                    {
                        "level": "overweight",
                        "score": 80,
                        "suggestion": "BMI 超重，建议控制饮食并增加运动。",
                        "condition": {"field": "bmi", "operator": "between", "min": 24, "max": 27.9},
                    },
                    {
                        "level": "obese",
                        "score": 60,
                        "suggestion": "BMI 肥胖，建议评估代谢风险并制定减重计划。",
                        "condition": {"field": "bmi", "operator": ">=", "value": 28},
                    },
                ],
            },
            {
                "rule_code": "BP_HIGH_SBP",
                "rule_name": "收缩压升高（SBP≥140）",
                "metric_code": "sbp",
                "data_type": "numeric",
                "weight": 1,
                "version": 1,
                "status": "active",
                "effective_start": now,
                "effective_end": None,
                "levels_json": [
                    {
                        "level": "high",
                        "score": 60,
                        "suggestion": "收缩压偏高，建议复测血压并减少盐摄入。",
                        "condition": {"field": "sbp", "operator": ">=", "value": 140},
                    }
                ],
            },
            {
                "rule_code": "HBsAg_POSITIVE",
                "rule_name": "乙肝表面抗原（HBsAg）阳性",
                "metric_code": "hbsag",
                "data_type": "boolean",
                "weight": 1,
                "version": 1,
                "status": "active",
                "effective_start": now,
                "effective_end": None,
                "levels_json": [
                    {
                        "level": "positive",
                        "score": 50,
                        "suggestion": "HBsAg 阳性，建议进一步做肝功能、乙肝五项/病毒载量评估并咨询医生。",
                        "condition": {"field": "hbsag", "operator": "==", "value": "阳性"},
                    }
                ],
            },
            {
                "rule_code": "US_FATTY_LIVER",
                "rule_name": "腹部彩超提示脂肪肝（关键字）",
                "metric_code": "ultrasound",
                "data_type": "text",
                "weight": 1,
                "version": 1,
                "status": "active",
                "effective_start": now,
                "effective_end": None,
                "levels_json": [
                    {
                        "level": "fatty_liver",
                        "score": 70,
                        "suggestion": "超声提示脂肪肝，建议控制体重、改善饮食结构并关注肝功能指标。",
                        "condition": {"field": "ultrasound", "operator": "contains", "value": "脂肪肝"},
                    }
                ],
            },
            {
                "rule_code": "GLU_DYNAMIC_HIGH",
                "rule_name": "空腹血糖动态阈值（按年龄/性别）",
                "metric_code": "fasting_glucose",
                "data_type": "dynamic",
                "weight": 1,
                "version": 1,
                "status": "active",
                "effective_start": now,
                "effective_end": None,
                "levels_json": [
                    {
                        "level": "high",
                        "score": 60,
                        "suggestion": "空腹血糖偏高（动态阈值），建议复查并评估糖代谢风险。",
                        "condition": {
                            "field": "fasting_glucose",
                            "operator": "dynamic",
                            "dynamic_threshold": {
                                "male": {"40-59": 6.3, "60-120": 6.5},
                                "female": {"40-59": 6.0, "60-120": 6.3},
                            },
                        },
                    }
                ],
            },
        ]

        for r in rules:
            upsert_single_rule(db, r)

        db.commit()
        print(f"Seed completed. Insert attempted: {len(rules)} rules")
    finally:
        db.close()


if __name__ == "__main__":
    main()

