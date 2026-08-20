"""
RuleWriterAgent — generates Python rule/transformation files for rules that don't
yet exist in the services, each exposing process(*args) as the entry point.
Output: {"filename": "...", "code": "..."}
"""
import json
from llm_clients.base_client import BaseLLMClient

SYSTEM_PROMPT = """You are a Python developer writing data validation and transformation functions.
Write a Python module that exposes a single function: process(*args)

Rules:
- For VALIDATE rules: process(*args) returns a dict {"valid": bool, "description": str}
- For TRANSFORM rules: process(*args) returns a dict {"outputs": {"field_name": transformed_value}}
- args are the input field values in the order specified
- The function must be self-contained (no external imports beyond stdlib and pandas)
- Do NOT use type annotations in the function signature
- Keep the code minimal and correct

Return ONLY valid JSON:
{"filename": "rule_key_name.py", "code": "the complete python code as a string"}"""


class RuleWriterAgent:
    def __init__(self, llm: BaseLLMClient):
        self._llm = llm

    def run(self, rule_key: str, rule_type: str, description: str, input_fields: list, output_fields: list) -> dict:
        user_message = (
            f"Rule key: {rule_key}\n"
            f"Rule type: {rule_type}\n"
            f"Description: {description}\n"
            f"Input fields (args order): {input_fields}\n"
            f"Output fields: {output_fields}\n\n"
            "Generate the Python module."
        )
        raw = self._llm.complete(SYSTEM_PROMPT, user_message)
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            import re
            match = re.search(r"```(?:json)?\s*([\s\S]+?)```", raw)
            if match:
                return json.loads(match.group(1))
            raise ValueError(f"RuleWriterAgent returned non-JSON output: {raw[:200]}")
