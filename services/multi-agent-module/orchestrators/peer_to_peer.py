"""
Peer-to-Peer orchestrator — agents communicate with each other through shared state.
Each agent can request output from another agent before proceeding.
SchemaAgent publishes schema → RuleMapperAgent reads it and publishes mappings
→ RuleWriterAgent reads mappings and writes missing rules.
"""
import httpx
from config import settings
from agents.schema_agent import SchemaAgent
from agents.rule_mapper_agent import RuleMapperAgent
from agents.rule_writer_agent import RuleWriterAgent
from llm_clients.base_client import BaseLLMClient


class PeerToPeerOrchestrator:
    def __init__(self, llm: BaseLLMClient):
        self._llm = llm
        self._schema_agent = SchemaAgent(llm)
        self._mapper_agent = RuleMapperAgent(llm)
        self._writer_agent = RuleWriterAgent(llm)
        # Shared state (message board between peers)
        self._state: dict = {}

    def run(self, csv_path: str, supplier_id: int, country: str) -> dict:
        self._state.clear()

        # SchemaAgent publishes schema to shared state
        csv_sample = SchemaAgent.sample_csv(csv_path)
        schema = self._schema_agent.run(csv_sample)
        self._state["schema"] = schema

        # RuleMapperAgent reads schema from shared state
        available_rules, available_transforms = self._fetch_existing_rules()
        self._state["available_rules"] = available_rules
        self._state["available_transforms"] = available_transforms

        mapping = self._mapper_agent.run(
            self._state["schema"],
            self._state["available_rules"],
            self._state["available_transforms"],
        )
        rule_mappings = mapping.get("rule_mappings", [])
        self._state["rule_mappings"] = rule_mappings

        # RuleWriterAgent reads mappings from shared state, generates missing rules
        existing_keys = {r.get("key_name") for r in available_rules} | {t.get("key_name") for t in available_transforms}
        generated_rules = []
        for m in self._state["rule_mappings"]:
            if m.get("rule_key") not in existing_keys:
                code_result = self._writer_agent.run(
                    rule_key=m["rule_key"],
                    rule_type=m["type"],
                    description=m.get("reason", ""),
                    input_fields=m.get("input_fields", []),
                    output_fields=m.get("output_fields", []),
                )
                generated_rules.append(code_result)
        self._state["generated_rules"] = generated_rules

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
