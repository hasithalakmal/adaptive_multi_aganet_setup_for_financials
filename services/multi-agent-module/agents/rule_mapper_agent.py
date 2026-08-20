"""
RuleMapperAgent — given a schema and existing rules/transformations from the services,
recommends which rules to apply to which columns and in what order.
Output: JSON list of rule mappings.
"""
import json
from llm_clients.base_client import BaseLLMClient

SYSTEM_PROMPT = """You are a financial data quality expert.
Given a CSV schema and a list of available validation rules and transformation rules,
recommend which rules should be applied to which columns.

Return ONLY valid JSON in this exact structure:
{
  "rule_mappings": [
    {
      "index": 1,
      "type": "TRANSFORM|VALIDATE",
      "rule_key": "the_rule_key_name",
      "input_fields": ["column_name"],
      "output_fields": ["column_name"],
      "reason": "brief reason"
    }
  ]
}
Order by recommended execution index. Return only rules that clearly apply."""


class RuleMapperAgent:
    def __init__(self, llm: BaseLLMClient):
        self._llm = llm

    def run(self, schema: dict, available_rules: list, available_transforms: list) -> dict:
        user_message = (
            f"CSV Schema:\n{json.dumps(schema, indent=2)}\n\n"
            f"Available Validation Rules:\n{json.dumps(available_rules, indent=2)}\n\n"
            f"Available Transformation Rules:\n{json.dumps(available_transforms, indent=2)}\n\n"
            "Recommend which rules to apply and in what order."
        )
        raw = self._llm.complete(SYSTEM_PROMPT, user_message)
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            import re
            match = re.search(r"```(?:json)?\s*([\s\S]+?)```", raw)
            if match:
                return json.loads(match.group(1))
            raise ValueError(f"RuleMapperAgent returned non-JSON output: {raw[:200]}")
