"""
RuleDeployer — uploads generated Python rule files and registers them
with the Validation Service or Transformation Service via API.
"""
import io
import json
import httpx
from config import settings


def deploy_rule(
    rule_key: str,
    rule_type: str,
    rule_name: str,
    description: str,
    python_code: str,
    input_fields: list,
    param_type: str = "SINGLE_FIELD",
) -> bool:
    """Deploy a new rule to the appropriate service. Returns True on success."""
    file_bytes = python_code.encode("utf-8")

    if rule_type == "VALIDATE":
        params_payload = [{"name": f, "data_type": "VARCHAR"} for f in input_fields]
        try:
            with httpx.Client(timeout=30) as client:
                resp = client.post(
                    f"{settings.VALIDATION_SERVICE_URL}/api/v1/rules",
                    data={
                        "rule_key": rule_key,
                        "rule_description": description,
                        "type": param_type,
                        "params": json.dumps(params_payload),
                    },
                    files={"python_file": (f"{rule_key}.py", io.BytesIO(file_bytes), "text/x-python")},
                )
                return resp.status_code in (200, 201, 409)
        except Exception:
            return False

    elif rule_type == "TRANSFORM":
        input_params = [{"name": f, "data_type": "VARCHAR"} for f in input_fields]
        output_params = [{"name": f, "data_type": "VARCHAR"} for f in input_fields]
        try:
            with httpx.Client(timeout=30) as client:
                resp = client.post(
                    f"{settings.TRANSFORMATION_SERVICE_URL}/api/v1/transformations",
                    data={
                        "transformation_key": rule_key,
                        "transformation_name": rule_name,
                        "description": description,
                        "type": param_type,
                        "input_params": json.dumps(input_params),
                        "output_params": json.dumps(output_params),
                    },
                    files={"python_file": (f"{rule_key}.py", io.BytesIO(file_bytes), "text/x-python")},
                )
                return resp.status_code in (200, 201, 409)
        except Exception:
            return False

    return False
