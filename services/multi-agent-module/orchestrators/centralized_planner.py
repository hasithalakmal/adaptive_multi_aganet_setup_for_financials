"""
Centralized Planner orchestrator — a coordinator LLM call decides the full plan
(which agents to invoke and in what order) before execution begins.
"""
import time
import httpx
from config import settings
from agents.utils import extract_json
from agents.schema_agent import SchemaAgent
from agents.rule_mapper_agent import RuleMapperAgent
from agents.rule_writer_agent import RuleWriterAgent
from agents.rule_discovery_agent import RuleDiscoveryAgent
from agents.field_mapping_agent import FieldMappingAgent
from services.rule_deployer import deploy_rule
from services import db_writer
from llm_clients.base_client import BaseLLMClient

COST_PER_1M = {
    # Per-model labels (preferred — set via model_label)
    "gpt-oss-20b":  {"in": 0.075, "out": 0.30},
    "gpt-oss-120b": {"in": 0.15,  "out": 0.60},
    "qwen3.8-27b":  {"in": 0.80,  "out": 4.00},
    "llama3.1-8b": {"in": 0.0,   "out": 0.0},
    "claude":      {"in": 3.00,  "out": 15.00},
    # Provider fallbacks (used when no label is set)
    "groq":   {"in": 0.59, "out": 0.79},
    "ollama": {"in": 0.0,  "out": 0.0},
}

PLANNER_SYSTEM = """You are an orchestration planner for a financial data pipeline.
Given a task description, decide which agents to run and in what order.
Always include all agents for a complete ingestion.
Return a JSON plan:
{
  "steps": [
    {"agent": "schema_agent|rule_discovery_agent|rule_mapper_agent|rule_writer_agent|field_mapping_agent", "reason": "..."}
  ]
}
Return ONLY valid JSON."""

_DEFAULT_STEPS = [
    {"agent": "schema_agent"},
    {"agent": "rule_discovery_agent"},
    {"agent": "rule_mapper_agent"},
    {"agent": "rule_writer_agent"},
    {"agent": "field_mapping_agent"},
]


def _calc_cost(model_name: str, tokens_in: int, tokens_out: int) -> float:
    rates = COST_PER_1M.get(model_name, {"in": 0.0, "out": 0.0})
    return (tokens_in / 1_000_000 * rates["in"]) + (tokens_out / 1_000_000 * rates["out"])


class CentralizedPlannerOrchestrator:
    def __init__(self, llm: BaseLLMClient):
        self._llm = llm
        self._schema_agent = SchemaAgent(llm)
        self._discovery_agent = RuleDiscoveryAgent(llm)
        self._mapper_agent = RuleMapperAgent(llm)
        self._writer_agent = RuleWriterAgent(llm)
        self._field_agent = FieldMappingAgent(llm)

    def run(self, csv_path: str, supplier_id: int, country: str,
            supplier_code: str = "", supplier_batch_id: int = 0) -> dict:
        t_start = time.time()
        total_in = total_out = 0
        agent_logs = []

        # Planner call
        t0 = time.time()
        plan_resp = self._llm.complete(
            PLANNER_SYSTEM,
            f"Ingest CSV for supplier {supplier_id} in {country}. Plan all required agent steps.",
        )
        total_in += plan_resp.tokens_in; total_out += plan_resp.tokens_out
        try:
            plan = extract_json(plan_resp.text)
        except (ValueError, Exception):
            plan = {"steps": _DEFAULT_STEPS}
        agent_logs.append({"agent": "planner", "tokens_in": plan_resp.tokens_in, "tokens_out": plan_resp.tokens_out,
                            "duration_ms": int((time.time() - t0) * 1000)})

        csv_sample = SchemaAgent.sample_csv(csv_path)
        available_rules_full, available_transforms_full = self._fetch_existing_rules()
        available_rules = self._slim_rules(available_rules_full)
        available_transforms = self._slim_rules(available_transforms_full)
        schema = {}
        rule_mappings = []
        generated_rules = []
        field_mappings = []
        rules_created = 0
        existing_keys: set = set()

        for step in plan.get("steps", _DEFAULT_STEPS):
            agent_name = step.get("agent", "")
            t0 = time.time()

            if agent_name == "schema_agent":
                schema = self._schema_agent.run(csv_sample)
                r = self._schema_agent.last_response
                total_in += r.tokens_in; total_out += r.tokens_out
                agent_logs.append({"agent": "schema_agent", "tokens_in": r.tokens_in, "tokens_out": r.tokens_out,
                                    "duration_ms": int((time.time() - t0) * 1000)})

            elif agent_name == "rule_discovery_agent":
                if not schema:
                    schema = self._schema_agent.run(csv_sample)
                discovery = self._discovery_agent.run(schema, available_rules, available_transforms)
                r = self._discovery_agent.last_response
                total_in += r.tokens_in; total_out += r.tokens_out
                new_rule_specs = discovery.get("new_rules", [])
                agent_logs.append({"agent": "rule_discovery_agent", "tokens_in": r.tokens_in, "tokens_out": r.tokens_out,
                                    "duration_ms": int((time.time() - t0) * 1000), "new_rules_found": len(new_rule_specs)})
                existing_keys = {r2.get("key_name", "") for r2 in available_rules} | \
                                {t2.get("key_name", "") for t2 in available_transforms}
                # Store specs for rule_writer step
                self._pending_specs = new_rule_specs

            elif agent_name == "rule_writer_agent":
                specs = getattr(self, "_pending_specs", [])
                for spec in specs:
                    rule_key = spec.get("rule_key", "")
                    if not rule_key or rule_key in existing_keys:
                        continue
                    t1 = time.time()
                    try:
                        code_result = self._writer_agent.run(
                            rule_key=rule_key,
                            rule_type=spec.get("rule_type", "VALIDATE"),
                            description=spec.get("description", ""),
                            input_fields=spec.get("input_fields", []),
                            output_fields=spec.get("output_fields", []),
                        )
                    except Exception:
                        continue
                    r = self._writer_agent.last_response
                    total_in += r.tokens_in; total_out += r.tokens_out
                    generated_rules.append(code_result)
                    deployed = deploy_rule(
                        rule_key=rule_key,
                        rule_type=spec.get("rule_type", "VALIDATE"),
                        rule_name=spec.get("rule_name", rule_key),
                        description=spec.get("description", ""),
                        python_code=code_result.get("code", ""),
                        input_fields=spec.get("input_fields", []),
                        param_type=spec.get("param_type", "SINGLE_FIELD"),
                    )
                    if deployed:
                        existing_keys.add(rule_key)
                        rules_created += 1
                    agent_logs.append({"agent": "rule_writer_agent", "rule_key": rule_key,
                                        "deployed": deployed, "tokens_in": r.tokens_in, "tokens_out": r.tokens_out,
                                        "duration_ms": int((time.time() - t1) * 1000)})
                if rules_created:
                    available_rules = self._slim_rules(self._fetch_existing_rules()[0])
                    available_transforms = self._slim_rules(self._fetch_existing_rules()[1])

            elif agent_name == "rule_mapper_agent":
                if not schema:
                    schema = self._schema_agent.run(csv_sample)
                mapping = self._mapper_agent.run(schema, available_rules, available_transforms)
                r = self._mapper_agent.last_response
                total_in += r.tokens_in; total_out += r.tokens_out
                rule_mappings = mapping.get("rule_mappings", [])
                agent_logs.append({"agent": "rule_mapper_agent", "tokens_in": r.tokens_in, "tokens_out": r.tokens_out,
                                    "duration_ms": int((time.time() - t0) * 1000), "rules_mapped": len(rule_mappings)})
                if supplier_code:
                    db_writer.save_rule_associations(supplier_code, country, rule_mappings)

            elif agent_name == "field_mapping_agent":
                if not schema:
                    schema = self._schema_agent.run(csv_sample)
                field_result = self._field_agent.run(schema)
                r = self._field_agent.last_response
                total_in += r.tokens_in; total_out += r.tokens_out
                field_mappings = field_result.get("mappings", [])
                agent_logs.append({"agent": "field_mapping_agent", "tokens_in": r.tokens_in, "tokens_out": r.tokens_out,
                                    "duration_ms": int((time.time() - t0) * 1000), "mappings": len(field_mappings)})
                if supplier_code:
                    db_writer.save_field_mappings(supplier_code, field_mappings)

        total_duration_ms = int((time.time() - t_start) * 1000)
        cost = _calc_cost(self._llm.model_name, total_in, total_out)

        if supplier_code:
            db_writer.log_ai_execution(
                supplier_code=supplier_code,
                supplier_batch_id=supplier_batch_id,
                ai_model=self._llm.model_name,
                communication_pattern="planner",
                agent_name="centralized_planner_orchestrator",
                tokens_in=total_in,
                tokens_out=total_out,
                cost_usd=cost,
                duration_ms=total_duration_ms,
                rules_mapped=len(rule_mappings),
                rules_created=rules_created,
                field_mappings_created=len(field_mappings),
            )

        return {
            "plan": plan,
            "schema": schema,
            "rule_mappings": rule_mappings,
            "generated_rules": generated_rules,
            "field_mappings": field_mappings,
            "ai_execution": {
                "total_tokens_in": total_in,
                "total_tokens_out": total_out,
                "estimated_cost_usd": round(cost, 6),
                "duration_ms": total_duration_ms,
                "rules_mapped": len(rule_mappings),
                "rules_created": rules_created,
                "field_mappings_created": len(field_mappings),
                "agent_details": agent_logs,
            },
        }

    @staticmethod
    def _slim_rules(rules: list, max_rules: int = 20) -> list:
        slimmed = []
        for r in rules[:max_rules]:
            slimmed.append({
                "rule_key": r.get("rule_key") or r.get("key_name") or r.get("transformation_key", ""),
                "name": r.get("rule_name") or r.get("transformation_name", ""),
                "description": (r.get("description") or "")[:120],
            })
        return slimmed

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
