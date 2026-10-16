"""
RuleWriterAgent — generates Python rule/transformation files for rules that don't
yet exist in the services, each exposing process(*args) as the entry point.
Output: {"filename": "...", "code": "..."}
"""
from llm_clients.base_client import BaseLLMClient, LLMResponse
from agents.utils import complete_json

SYSTEM_PROMPT = """You are a Python developer writing data validation and transformation functions.
Write a Python module that exposes a single function: process(*args)

Rules:
- For VALIDATE rules: process(*args) returns a dict {"valid": bool, "description": str}
- For TRANSFORM rules: process(*args) returns a dict {"outputs": {"field_name": transformed_value}}
- args are the input field values in the order specified
- The function must be self-contained (no external imports beyond stdlib and pandas)
- Do NOT use type annotations in the function signature
- CRITICAL: keep the code SHORT (under 20 lines). Do NOT embed large hardcoded lists
  (e.g. full ISO country-code tables). Use simple heuristics instead: length checks,
  regex patterns, type/format checks, membership in a SMALL set (max ~10 items).

Return ONLY valid JSON (compact, no markdown):
{"filename": "rule_key_name.py", "code": "the complete python code as a string"}"""


class RuleWriterAgent:
    def __init__(self, llm: BaseLLMClient):
        self._llm = llm
        self.last_response: LLMResponse = None

    def run(self, rule_key: str, rule_type: str, description: str, input_fields: list, output_fields: list) -> dict:
        user_message = (
            f"Rule key: {rule_key}\n"
            f"Rule type: {rule_type}\n"
            f"Description: {description}\n"
            f"Input fields (args order): {input_fields}\n"
            f"Output fields: {output_fields}\n\n"
            "Generate the Python module."
        )
        try:
            resp, data = complete_json(self._llm, SYSTEM_PROMPT, user_message)
            self.last_response = resp
            return data
        except ValueError as e:
            raise ValueError(f"RuleWriterAgent failed: {e}")
