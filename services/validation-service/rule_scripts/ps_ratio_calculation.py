import math

def process(*args):
    marketcap, sales, ps_ratio = args[:3]
    if marketcap is None or sales is None or ps_ratio is None:
        return {"valid": False, "description": "Missing values"}
    if not all([marketcap, sales, ps_ratio]):
        return {"valid": False, "description": "Zero or empty values"}
    expected = marketcap / sales
    diff = abs(ps_ratio - expected) / expected if expected != 0 else abs(ps_ratio)
    is_valid = diff <= 0.01 or math.isclose(ps_ratio, expected, rel_tol=0.01)
    status = "PASS" if is_valid else f"FAIL: expected {expected:.4f}, got {ps_ratio:.4f}"
    return {"valid": is_valid, "description": status}