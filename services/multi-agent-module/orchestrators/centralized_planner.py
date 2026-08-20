"""
Centralized Planner orchestrator — a coordinator LLM call decides the full plan
(which agents to invoke and with what inputs) before agents are executed.
"""
import json
import httpx
from config import settings
from agents.schema_agent import SchemaAgent
from agents.rule_mapper_agent import RuleMapperAgent
from agents.rule_writer_agent import RuleWriterAgent
from llm_clients.base_client import BaseLLMClient

PLANNER_SYSTEM = """You are an orchestration planner for a financial data pipeline.
Given a task description, decide which agents to run and in what order.
Return a JSON plan:
{
  "steps": [
    {"agent": "schema_agent|rule_mapper_agent|rule_writer_agent", "reason": "..."}
  ]
}
Return ONLY valid JSON."""


class CentralizedPlannerOrchestrator:
    def __init__(self, llm: BaseLLMClient):
        self._llm = llm
        self._schema_agent = SchemaAgent(llm)
        self._mapper_agent = RuleMapperAgent(llm)
        self._writer_agent = RuleWriterAgent(llm)

    def run(self, csv_path: str, supplier_id: int, country: str) -> dict:
        # Ask planner to determine execution plan
        plan_raw = self._llm.complete(
            PLANNER_SYSTEM,
            f"Ingest a CSV file for supplier {supplier_id} in country {country}. Determine the agent steps.",
        )
        try:
            plan = json.loads(plan_raw)
        except json.JSONDecodeError:
            plan = {"steps": [
                {"agent": "schema_agent"},
                {"agent": "rule_mapper_agent"},
                {"agent": "rule_writer_agent"},
            ]}

        # Fetch dependencies
        csv_sample = SchemaAgent.sample_csv(csv_path)
        available_rules, available_transforms = self._fetch_existing_rules()
        schema = {}
        rule_mappings = []
        generated_rules = []

        for step in plan.get("steps", []):
            agent_name = step.get("agent", "")
            if agent_name == "schema_agent":
                schema = self._schema_agent.run(csv_sample)
            elif agent_name == "rule_mapper_agent":
                mapping = self._mapper_agent.run(schema, available_rules, available_transforms)
                rule_mappings = mapping.get("rule_mappings", [])
            elif agent_name == "rule_writer_agent":
                existing_keys = {r.get("key_name") for r in available_rules} | {t.get("key_name") for t in available_transforms}
                for m in rule_mappings:
                    if m.get("rule_key") not in existing_keys:
                        code_result = self._writer_agent.run(
                            rule_key=m["rule_key"],
                            rule_type=m["type"],
                            description=m.get("reason", ""),
                            input_fields=m.get("input_fields", []),
                            output_fields=m.get("output_fields", []),
                        )
                        generated_rules.append(code_result)

        return {
            "plan": plan,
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
