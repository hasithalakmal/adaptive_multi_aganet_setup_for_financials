import math

def process(*args):
    try:
        pat, hc, eps = args
    except:
        return {"valid": False, "description": "Insufficient arguments"}
    if not all([pat is not None, hc is not None, eps is not None]):
        return {"valid": False, "description": "Missing required values"}
    try:
        pat, hc, eps = float(pat), float(hc), float(eps)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Values must be numeric"}
    if hc == 0:
        return {"valid": False, "description": "Headcount cannot be zero"}
    expected = pat / hc
    tolerance = max(abs(expected) * 0.05, 0.01)
    is_valid = math.isclose(eps, expected, rel_tol=0, abs_tol=tolerance)
    return {"valid": is_valid, "description": f"EPS {eps} vs expected {expected:.4f}"}