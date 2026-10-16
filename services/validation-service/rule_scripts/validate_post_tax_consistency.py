import math

def process(*args):
    pbt, tax, pat = args
    if any(x is None for x in (pbt, tax, pat)):
        return {"valid": False, "description": "Missing value"}
    try:
        calculated = pbt - tax
        tol = max(abs(calculated) * 0.01, 0.01)
        is_valid = abs(calculated - pat) <= tol
        desc = "Consistent" if is_valid else f"Mismatch: expected {calculated:.4f}, got {pat:.4f}"
        return {"valid": is_valid, "description": desc}
    except Exception as e:
        return {"valid": False, "description": f"Error: {str(e)}"}