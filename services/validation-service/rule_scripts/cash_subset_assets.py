import re

def process(cash_usd_m, total_assets_usd_m):
    c = float(cash_usd_m) if cash_usd_m is not None else 0.0
    t = float(total_assets_usd_m) if total_assets_usd_m is not None else 0.0
    if c > t:
        return {"valid": False, "description": "Cash exceeds Total Assets"}
    return {"valid": True, "description": "Cash within Total Assets"}