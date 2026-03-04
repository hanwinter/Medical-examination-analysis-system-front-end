from datetime import datetime
from typing import Any, Dict, List

from sqlalchemy import and_, or_
from sqlalchemy.orm import Session

from app.engine.composite_rule_engine import CompositeRuleEngine
from app.engine.condition_evaluator import ConditionEvaluator
from app.engine.single_rule_engine import SingleRuleEngine
from app.models.composite_rule import CompositeRule
from app.models.single_rule import SingleRule


class AnalysisService:
    """对外暴露的医学规则分析服务。"""

    def __init__(self, db: Session) -> None:
        self._db = db
        self._evaluator = ConditionEvaluator()
        self._single_engine = SingleRuleEngine(self._evaluator)
        self._composite_engine = CompositeRuleEngine()

    def _load_active_single_rules(self) -> List[SingleRule]:
        now = datetime.utcnow()
        return (
            self._db.query(SingleRule)
            .filter(
                SingleRule.status == "active",
                or_(SingleRule.effective_start.is_(None), SingleRule.effective_start <= now),
                or_(SingleRule.effective_end.is_(None), SingleRule.effective_end >= now),
            )
            .all()
        )

    def _load_active_composite_rules(self) -> List[CompositeRule]:
        now = datetime.utcnow()
        return (
            self._db.query(CompositeRule)
            .filter(
                CompositeRule.status == "active",
                or_(CompositeRule.effective_start.is_(None), CompositeRule.effective_start <= now),
                or_(CompositeRule.effective_end.is_(None), CompositeRule.effective_end >= now),
            )
            .all()
        )

    def analyze(self, exam_data: Dict[str, Any]) -> Dict[str, Any]:
        """执行一次完整的个人体检规则分析。"""
        single_rules = self._load_active_single_rules()
        composite_rules = self._load_active_composite_rules()

        single_results: List[Dict[str, Any]] = []
        for rule in single_rules:
            result = self._single_engine.evaluate(rule, exam_data)
            if result:
                single_results.append(result)

        composite_results: List[Dict[str, Any]] = []
        for rule in composite_rules:
            result = self._composite_engine.evaluate(rule, single_results)
            if result:
                composite_results.append(result)

        return {
            "single_results": single_results,
            "composite_results": composite_results,
        }

