def process(total_assets, total_liabilities, total_equity):
    try:
        a, l, e = float(total_assets), float(total_liabilities), float(total_equity)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Input fields must be numeric"}
    diff = abs(a - (l + e))
    tol = max(0.01, 0.01 * max(abs(a), abs(l), abs(e)))
    if diff <= tol:
        return {"valid": True, "description": f"Assets ({a}) = Liabilities ({l}) + Equity ({e})"}
    return {"valid": False, "description": f"Mismatch: Assets={a}, Liabilities+Equity={l+e}, diff={diff}"}