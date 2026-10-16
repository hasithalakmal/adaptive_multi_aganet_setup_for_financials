def process(*args):
    liabilities, equity, assets = args
    if any(v is None for v in [liabilities, equity, assets]):
        return {"valid": False, "description": "Missing values"}
    try:
        tolerance = 0.01 * max(abs(assets), 1)
        valid = abs(liabilities + equity - assets) <= tolerance
    except (TypeError, ValueError):
        return {"valid": False, "description": "Non-numeric values"}
    desc = f"Liabilities ({liabilities}) + Equity ({equity}) {'equals' if valid else 'does not equal'} Assets ({assets})"
    return {"valid": valid, "description": desc}