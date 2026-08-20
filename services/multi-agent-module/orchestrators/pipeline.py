"""
Pipeline orchestrator — agents run in sequence:
SchemaAgent → RuleMapperAgent → RuleWriterAgent (for any missing rules)
Each agent's output feeds directly into the next.
"""
import httpx
from config import settings
from agents.schema_agent import SchemaAgent
from agents.rule_mapper_agent import RuleMapperAgent
from agents.rule_writer_agent import RuleWriterAgent
from llm_clients.base_client import BaseLLMClient


class PipelineOrchestrator:
    def __init__(self, llm: BaseLLMClient):
        self._schema_agent = SchemaAgent(llm)
        self._mapper_agent = RuleMapperAgent(llm)
        self._writer_agent = RuleWriterAgent(llm)

    def run(self, csv_path: str, supplier_id: int, country: str) -> dict:
        # Step 1 — analyse schema
        csv_sample = SchemaAgent.sample_csv(csv_path)
        schema = self._schema_agent.run(csv_sample)

        # Step 2 — fetch existing rules/transforms from services
        available_rules, available_transforms = self._fetch_existing_rules()

        # Step 3 — map rules to columns
        mapping = self._mapper_agent.run(schema, available_rules, available_transforms)
        rule_mappings = mapping.get("rule_mappings", [])

        # Step 4 — write missing rules
        existing_keys = {r["key_name"] for r in available_rules} | {t["key_name"] for t in available_transforms}
        generated_rules = []
        for m in rule_mappings:
            if m["rule_key"] not in existing_keys:
                code_result = self._writer_agent.run(
                    rule_key=m["rule_key"],
                    rule_type=m["type"],
                    description=m.get("reason", ""),
                    input_fields=m.get("input_fields", []),
                    output_fields=m.get("output_fields", []),
                )
                generated_rules.append(code_result)

        return {
            "schema": schema,
            "rule_mappings": rule_mappings,
            "generated_rules": generated_rules,
        }

    def _fetch_existing_rules(self) -> tuple[list, list]:
        rules, transforms = [], []
        try:
            with httpx.Client(timeout=10) as client:
                r = client.get(f"{settings.VALIDATION_SERVICE_URL}/api/v1/rules")
                if r.is_success:
                    rules = r.json()
        except Exception:
            pass
        try:
            with httpx.Client(timeout=10) as client:
                t = client.get(f"{settings.TRANSFORMATION_SERVICE_URL}/api/v1/transformations")
                if t.is_success:
                    transforms = t.json()
        except Exception:
            pass
        return rules, transforms
