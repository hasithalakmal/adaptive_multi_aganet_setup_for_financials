"""
MULTI_FIELD validation — max_value_check
Fails if the numeric value exceeds a specified maximum.

Input params (in order):
  index 0 — decimal_value  (DECIMAL)  : the field being validated
  index 1 — decimal_max    (DECIMAL)  : the maximum allowed value (inclusive)

Returns: { "valid": bool, "description": str }
"""


def process(*args):
    raw_value = args[0]
    raw_max = args[1]

    try:
        value = float(str(raw_value).replace(",", ""))
    except (ValueError, TypeError):
        return {"valid": False, "description": f"'{raw_value}' is not a valid number."}

    try:
        max_val = float(str(raw_max).replace(",", ""))
    except (ValueError, TypeError):
        return {"valid": False, "description": f"Max threshold '{raw_max}' is not a valid number."}

    if value <= max_val:
        return {"valid": True, "description": f"{value} is within the maximum of {max_val}."}
    return {
        "valid": False,
        "description": f"{value} exceeds the maximum allowed value of {max_val}.",
    }
