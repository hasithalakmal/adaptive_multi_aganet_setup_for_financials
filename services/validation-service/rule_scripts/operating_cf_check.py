import re

def process(cash_usd_m):
    if cash_usd_m is None:
        return {"valid": False, "description": "Cash value is missing."}
    try:
        c = float(cash_usd_m)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Cash value is not a valid number."}
    if c >= 0:
        return {"valid": True, "description": f"Cash on balance sheet is non-negative ({c})."}
    return {"valid": False, "description": f"Cash on balance sheet is negative ({c})."}