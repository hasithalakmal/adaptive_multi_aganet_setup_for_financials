import math

def process(*args):
    val = args[0] if len(args) > 0 else 0
    if not isinstance(val, (int, float)) or math.isnan(val):
        return {"valid": False, "description": "Not a valid number"}
    if val <= 0:
        return {"valid": False, "description": "Must be positive"}
    return {"valid": True, "description": "Valid market cap"}