import pandas as pd

def process(cash_usd_m):
    if cash_usd_m is None:
        return {"valid": False, "description": "value is None"}
    try:
        v = float(cash_usd_m)
    except (TypeError, ValueError):
        return {"valid": False, "description": "not numeric"}
    valid = v >= 0
    return {"valid": valid, "description": ("non-negative" if valid else "negative value")}