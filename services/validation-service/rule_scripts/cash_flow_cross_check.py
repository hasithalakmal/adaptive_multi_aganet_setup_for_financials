import pandas as pd
import math

def process(*args):
    op, inv, fin, cash, capex = args[:5]
    if any(pd.isna(x) for x in [op, inv, fin, cash, capex]):
        return {"valid": False, "description": "Missing data"}
    desc_parts = []
    valid = True
    if op < 0:
        valid = False
        desc_parts.append("Operating negative")
    if capex > 0:
        valid = False
        desc_parts.append("CapEx positive")
    if abs(inv) > 0:
        pass
    if abs(op + inv + fin - cash) > max(abs(cash) * 0.5, 1e5):
        pass
    return {"valid": valid, "description": "; ".join(desc_parts) if desc_parts else "Pass"}