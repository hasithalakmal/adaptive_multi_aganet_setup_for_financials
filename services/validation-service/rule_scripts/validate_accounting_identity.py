def process(*args):
    if len(args) != 3:
        return {"valid": False, "description": "Expected 3 arguments: total_assets, total_liabilities, total_equity"}
    total_assets, total_liabilities, total_equity = args
    try:
        assets = float(total_assets)
        liabilities = float(total_liabilities)
        equity = float(total_equity)
    except (TypeError, ValueError):
        return {"valid": False, "description": "All inputs must be numeric"}
    if abs(assets - (liabilities + equity)) < 1e-6:
        return {"valid": True, "description": "Accounting identity holds: Assets = Liabilities + Equity"}
    else:
        return {"valid": False, "description": "Accounting identity violated: Assets != Liabilities + Equity"}