def process(total_debt_usd_m, total_assets_usd_m):
    try:
        debt = float(total_debt_usd_m)
        assets = float(total_assets_usd_m)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Inputs must be numeric"}
    if assets <= 0:
        return {"valid": False, "description": "Total assets must be positive"}
    ratio = debt / assets
    if ratio > 1.0:
        return {"valid": False, "description": f"Debt/Assets ratio {ratio:.2f} exceeds 100%, likely data error"}
    return {"valid": True, "description": f"Debt/Assets ratio {ratio:.2f} is within acceptable range"}