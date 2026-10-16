import math

def process(*args):
    if len(args) != 4:
        return {"valid": False, "description": "Expected 4 arguments"}
    ta, tl, se, mi = args
    try:
        ta, tl, se, mi = float(ta), float(tl), float(se), float(mi)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Non-numeric input"}
    expected = tl + se + mi
    denom = max(abs(ta), 1e-9)
    ok = math.isclose(ta, expected, rel_tol=1e-3, abs_tol=denom * 1e-3)
    if ok:
        return {"valid": True, "description": f"Total assets {ta:.0f} approx matches liabilities+equity {expected:.0f}"}
    return {"valid": False, "description": f"Mismatch: total_assets={ta:.0f}, liabilities+equity={expected:.0f}, diff={ta-expected:.0f}"}
