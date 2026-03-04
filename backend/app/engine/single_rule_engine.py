from typing import Any, Dict, Optional

from app.engine.condition_evaluator import ConditionEvaluator
from app.models.single_rule import SingleRule


class SingleRuleEngine:
    """执行单一规则（原子规则）。"""

    def __init__(self, evaluator: ConditionEvaluator) -> None:
        self._evaluator = evaluator

    def evaluate(self, rule: SingleRule, exam_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        levels = rule.levels_json or []
        for level in levels:
            condition = level.get("condition")
            if not condition:
                continue
            if self._evaluator.evaluate(exam_data, condition):
                return {
                    "rule_code": rule.rule_code,
                    "rule_name": rule.rule_name,
                    "level": level.get("level"),
                    "score": level.get("score"),
                    "suggestion": level.get("suggestion"),
                }

        return None

