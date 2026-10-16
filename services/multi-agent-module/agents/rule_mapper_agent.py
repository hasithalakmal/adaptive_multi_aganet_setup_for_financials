"""
RuleMapperAgent — given a schema and existing rules/transformations from the services,
recommends which rules to apply to which columns and in what order.
Output: JSON list of rule mappings.
"""
import json
from llm_clients.base_client import BaseLLMClient, LLMResponse
from agents.utils import complete_json

SYSTEM_PROMPT = """You are a financial data quality expert.
Map CSV columns to validation/transformation rules. Be concise.
Return ONLY compact JSON (no whitespace):
{"rule_mappings":[{"index":1,"type":"VALIDATE","rule_key":"key","input_fields":["col"],"output_fields":["col"]}]}
Only include rules that clearly apply. No explanation."""


class RuleMapperAgent:
    def __init__(self, llm: BaseLLMClient):
        self._llm = llm
        self.last_response: LLMResponse = None

    def run(self, schema: dict, available_rules: list, available_transforms: list) -> dict:
        user_message = (
            f"CSV Schema:\n{json.dumps(schema, indent=2)}\n\n"
            f"Available Validation Rules:\n{json.dumps(available_rules, indent=2)}\n\n"
            f"Available Transformation Rules:\n{json.dumps(available_transforms, indent=2)}\n\n"
            "Recommend which rules to apply and in what order."
        )
        try:
            resp, data = complete_json(self._llm, SYSTEM_PROMPT, user_message)
            self.last_response = resp
            return data
        except ValueError as e:
            raise ValueError(f"RuleMapperAgent failed: {e}")
