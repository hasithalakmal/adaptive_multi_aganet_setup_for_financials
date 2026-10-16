def process(*args):
    ta, tl, se, mi = args
    try:
        ta, tl, se, mi = map(float, (ta, tl, se, mi))
    except Exception:
        return {"valid": False, "description": "Non-numeric input"}
    rhs = tl + se + mi
    diff = abs(ta - rhs)
    tol = max(1e-6, 0.001 * max(abs(ta), abs(rhs)))
    if diff <= tol:
        return {"valid": True, "description": "Balance sheet equation holds"}
    return {"valid": False, "description": f"Total assets ({ta}) != liabilities+equity+minority ({rhs}); diff={diff:.2f}"}
