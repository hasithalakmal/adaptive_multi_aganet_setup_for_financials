"""
SINGLE_FIELD validation — integer_check
Fails if the value cannot be parsed as a whole integer (i.e. has decimal part).
'42', '0', '-5' → valid.  '3.14', 'abc' → invalid.

Input param (index 0):  text_value (TEXT)

Returns: { "valid": bool, "description": str }
"""


def process(*args):
    value = args[0]
    if value is None or str(value).strip() == "":
        return {"valid": False, "description": "Value is empty."}
    cleaned = str(value).strip().replace(",", "")
    try:
        parsed = float(cleaned)
        if parsed == int(parsed):
            return {"valid": True, "description": f"{cleaned} is a valid integer."}
        return {
            "valid": False,
            "description": f"'{cleaned}' has a fractional part. Expected a whole integer.",
        }
    except ValueError:
        return {"valid": False, "description": f"'{cleaned}' cannot be parsed as a number."}
