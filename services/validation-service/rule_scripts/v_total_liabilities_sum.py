import math
def process(*args):
    if len(args)!=3 or any(x is None for x in args): return {"valid": False, "description": "Missing input fields."}
    tnc, tc, tot = args
    try:
        d = abs((tnc + tc) - tot)
        tol = max(1.0, abs(tot) * 1e-6)
        v = d <= tol
    except Exception:
        return {"valid": False, "description": "Non-numeric input."}
    return {"valid": v, "description": ("OK: total liabilities equals sum of current and non-current." if v else f"Mismatch: sum={tnc+tc} vs total={tot} (diff={d}).") if v else f"FAIL: sum differs from total by {d}."}
