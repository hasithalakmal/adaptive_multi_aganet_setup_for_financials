def process(*args):
    marketcap, sales, ps_ratio = args
    try:
        expected = marketcap / sales if sales else None
    except Exception:
        return {"valid": False, "description": "Invalid numeric inputs"}
    if expected is None:
        return {"valid": False, "description": "Sales cannot be zero"}
    # Allow small floating‑point tolerance
    if abs(expected - ps_ratio) <= 1e-6:
        return {"valid": True, "description": "ps_ratio matches marketcap/sales"}
    return {"valid": False, "description": f"ps_ratio {ps_ratio} differs from marketcap/sales {expected}"}