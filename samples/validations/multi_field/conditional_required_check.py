"""
MULTI_FIELD validation — conditional_required_check
If field_a is non-empty, field_b must also be non-empty.
Useful for "if tax code is present, tax amount must also be filled".

Input params (in order):
  index 0 — text_field_a  (TEXT)  : the trigger field
  index 1 — text_field_b  (TEXT)  : the field that becomes required when field_a is present

Returns: { "valid": bool, "description": str }
"""

_NULLS = {"", " ", "  ", "nan", "NaN", "null", "Null", "NULL", "None", "none", "NA", "N/A", "n/a"}


def _is_empty(v) -> bool:
    return v is None or str(v).strip() in _NULLS


def process(*args):
    field_a = args[0]
    field_b = args[1]

    if _is_empty(field_a):
        return {"valid": True, "description": "Field A is empty — no conditional requirement applies."}

    if _is_empty(field_b):
        return {
            "valid": False,
            "description": f"Field B is required when Field A ('{field_a}') is present but Field B is empty.",
        }

    return {
        "valid": True,
        "description": f"Both Field A ('{field_a}') and Field B ('{field_b}') are present.",
    }
