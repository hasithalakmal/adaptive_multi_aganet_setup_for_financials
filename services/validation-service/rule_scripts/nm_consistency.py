import math, re

def process(*args):
    n, r, m = args[:3]
    if None in [n, r, m]:
        return {"valid": False, "description": "Missing values"}
    try:
        exp = float(n) / float(r) if r != 0 else 0
        tol = 0.01
        ok = abs(float(m) - exp) <= tol or math.isclose(float(m), exp, rel_tol=0, abs_tol=tol)
    except (ValueError, ZeroDivisionError, TypeError):
        return {"valid": False, "description": "Invalid numeric conversion"}
    return {"valid": bool(ok), "description": "Net margin %s expected %s" % ("consistent with" if ok else "inconsistent with", exp)}