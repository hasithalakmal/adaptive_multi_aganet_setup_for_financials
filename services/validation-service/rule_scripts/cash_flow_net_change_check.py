
import pandas as pd

def process(*args):
    a, b, c, d = args[0], args[1], args[2], args[3]
    if any(v is None or pd.isna(v) for v in (a, b, c, d)):
        return {"valid": False, "description": "Missing values in inputs"}
    calculated = a + b + c
    diff = abs(calculated - d)
    if diff < 1e-6:
        return {"valid": True, "description": "Net change in cash matches sum of components"}
    return {"valid": False, "description": f"Mismatch: calculated {calculated} vs report {d}"}
