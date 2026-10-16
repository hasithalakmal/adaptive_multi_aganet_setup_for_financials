"""
RuleDiscoveryAgent — analyses schema against existing rules to identify gaps:
fields that need validation or transformation but have no matching existing rule.
Output: list of new rule specs to be written and deployed.
"""
import json
from llm_clients.base_client import BaseLLMClient, LLMResponse
from agents.utils import complete_json

SYSTEM_PROMPT = """You are a financial data quality expert.
Identify genuinely missing validation/transformation rules for this CSV schema.
Return ONLY compact JSON (no whitespace):
{"new_rules":[{"rule_key":"key","rule_type":"VALIDATE","rule_name":"Name","description":"desc","input_fields":["col"],"output_fields":["col"],"param_type":"SINGLE_FIELD"}]}
Return {"new_rules":[]} if all fields are covered. No duplicates of existing rules."""


class RuleDiscoveryAgent:
    def __init__(self, llm: BaseLLMClient):
        self._llm = llm
        self.last_response: LLMResponse = LLMResponse(text="", tokens_in=0, tokens_out=0, model="")

    def run(self, schema: dict, available_rules: list, available_transforms: list) -> dict:
        user_message = (
            f"CSV Schema:\n{json.dumps(schema, indent=2)}\n\n"
            f"Existing Validation Rules:\n{json.dumps(available_rules, indent=2)}\n\n"
            f"Existing Transformation Rules:\n{json.dumps(available_transforms, indent=2)}\n\n"
            "Identify any genuinely missing rules needed for this dataset."
        )
        try:
            resp, data = complete_json(self._llm, SYSTEM_PROMPT, user_message)
            self.last_response = resp
            return data
        except ValueError:
            self.last_response = LLMResponse(text="", tokens_in=0, tokens_out=0, model="")
            return {"new_rules": []}
