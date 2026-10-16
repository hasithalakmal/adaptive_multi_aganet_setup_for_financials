def process(*args):
    try:
        total_liabilities, total_equity = args[0], args[1]
        total_assets = args[2] if len(args) > 2 else None
    except Exception:
        return {"valid": False, "description": "Insufficient arguments"}
    if total_assets is None:
        return {"valid": False, "description": "Missing total_assets"}
    try:
        liab = float(total_liabilities)
        eq = float(total_equity)
        assets = float(total_assets)
    except Exception:
        return {"valid": False, "description": "Non-numeric values"}
    if abs(liab + eq - assets) < 1e-6:
        return {"valid": True, "description": "Balance sheet balances"}
    return {"valid": False, "description": f"Liabilities+Equity ({liab+eq}) != Assets ({assets})"}
