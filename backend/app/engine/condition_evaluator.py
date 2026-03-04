from typing import Any, Dict


class ConditionEvaluator:
    """通用条件执行器，支持多种数据类型与运算符。"""

    def evaluate(self, data: Dict[str, Any], condition: Dict[str, Any]) -> bool:
        # 组合条件
        if "logic" in condition:
            return self._evaluate_group(data, condition)

        field = condition["field"]
        operator = condition["operator"]
        actual = data.get(field)

        if operator == ">=":
            return actual >= condition["value"]
        if operator == "<=":
            return actual <= condition["value"]
        if operator == ">":
            return actual > condition["value"]
        if operator == "<":
            return actual < condition["value"]
        if operator == "==":
            return actual == condition["value"]
        if operator == "!=":
            return actual != condition["value"]
        if operator == "between":
            return condition["min"] <= actual <= condition["max"]
        if operator == "contains":
            return condition["value"] in str(actual)
        if operator == "not_contains":
            return condition["value"] not in str(actual)
        if operator == "percentile":
            return actual >= condition["percentile"]
        if operator == "dynamic":
            return self._evaluate_dynamic(data, condition)

        return False

    def _evaluate_group(self, data: Dict[str, Any], condition: Dict[str, Any]) -> bool:
        logic = condition["logic"]
        results = [self.evaluate(data, c) for c in condition["conditions"]]

        if logic == "AND":
            return all(results)
        if logic == "OR":
            return any(results)

        return False

    def _evaluate_dynamic(self, data: Dict[str, Any], condition: Dict[str, Any]) -> bool:
        """按年龄 / 性别 动态阈值判断。"""
        age = data.get("age")
        gender = data.get("gender")
        value = data.get(condition["field"])

        threshold_map = condition["dynamic_threshold"]
        gender_map = threshold_map.get(gender)
        if not gender_map or age is None or value is None:
            return False

        for age_range, threshold in gender_map.items():
            min_age, max_age = map(int, age_range.split("-"))
            if min_age <= age <= max_age:
                return value >= threshold

        return False

