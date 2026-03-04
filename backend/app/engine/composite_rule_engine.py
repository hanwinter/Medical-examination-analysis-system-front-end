from typing import Any, Dict, List, Optional

from app.models.composite_rule import CompositeRule


class CompositeRuleEngine:
    """组合规则执行器，基于单一规则结果进行聚合。"""

    def evaluate(
        self,
        rule: CompositeRule,
        single_results: List[Dict[str, Any]],
    ) -> Optional[Dict[str, Any]]:
        children_codes = rule.children or []
        matched = [r for r in single_results if r["rule_code"] in children_codes]

        if rule.logic == "AND" and len(matched) != len(children_codes):
            return None
        if rule.logic == "OR" and not matched:
            return None

        scores = [r.get("score") for r in matched if r.get("score") is not None]
        if not scores:
            return None

        strategy = rule.score_strategy or "avg"
        if strategy == "sum":
            final_score = sum(scores)
        elif strategy == "max":
            final_score = max(scores)
        else:
            final_score = sum(scores) / len(scores)

        return {
            "rule_code": rule.rule_code,
            "rule_name": rule.rule_name,
            "score": final_score,
            "matched_rules": matched,
        }

