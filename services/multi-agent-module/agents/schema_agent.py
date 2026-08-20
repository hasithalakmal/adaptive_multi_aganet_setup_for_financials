"""
SchemaAgent — analyses a CSV sample and returns a structured schema description.
Output: JSON with column names, inferred types, and sample values.
"""
import json
import pandas as pd
from llm_clients.base_client import BaseLLMClient

SYSTEM_PROMPT = """You are a data schema analysis expert.
Given a CSV sample, extract a JSON schema with the following structure:
{
  "columns": [
    {"name": "column_name", "inferred_type": "string|integer|float|date|boolean", "sample_values": ["v1","v2","v3"], "nullable": true|false}
  ]
}
Return ONLY valid JSON with no additional text."""


class SchemaAgent:
    def __init__(self, llm: BaseLLMClient):
        self._llm = llm

    def run(self, csv_sample: str) -> dict:
        user_message = f"Analyse this CSV sample and return the JSON schema:\n\n{csv_sample}"
        raw = self._llm.complete(SYSTEM_PROMPT, user_message)
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            # Try to extract JSON block if the LLM wrapped it in markdown
            import re
            match = re.search(r"```(?:json)?\s*([\s\S]+?)```", raw)
            if match:
                return json.loads(match.group(1))
            raise ValueError(f"SchemaAgent returned non-JSON output: {raw[:200]}")

    @staticmethod
    def sample_csv(csv_path: str, n_rows: int = 10) -> str:
        df = pd.read_csv(csv_path, dtype=str, nrows=n_rows).fillna("")
        return df.to_csv(index=False)
