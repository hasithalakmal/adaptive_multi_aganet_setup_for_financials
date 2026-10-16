import numpy as np
def process(*args):
    tax = args[0]
    if tax is None or (isinstance(tax, float) and np.isnan(tax)):
        return {"valid": False, "description": "Tax expense is missing or NaN"}
    if float(tax) < 0:
        return {"valid": False, "description": "Tax expense is negative (may indicate tax benefit; verify against pretax income)"}
    return {"valid": True, "description": "Tax expense is non-negative"}