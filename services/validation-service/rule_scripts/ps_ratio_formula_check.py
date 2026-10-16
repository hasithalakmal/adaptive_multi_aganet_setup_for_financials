import math

def process(marketcap, sales, ps_ratio):
    if marketcap is None or sales is None or ps_ratio is None:
        return {"valid": False, "description": "Missing values"}
    if marketcap <= 0 or sales <= 0 or ps_ratio <= 0:
        return {"valid": False, "description": "Values must be positive"}
    expected = marketcap / sales
    valid = math.isclose(ps_ratio, expected, rel_tol=0.02, abs_tol=0.0001)
    return {"valid": valid, "description": "PS ratio matches formula" if valid else f"PS ratio mismatch: expected ~{expected:.4f}, got {ps_ratio}"}