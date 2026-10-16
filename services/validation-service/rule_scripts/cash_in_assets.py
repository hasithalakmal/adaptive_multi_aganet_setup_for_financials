def process(cash_usd_m, total_assets_usd_m):
    try:
        cash = float(cash_usd_m)
        assets = float(total_assets_usd_m)
        valid = cash <= assets
    except (TypeError, ValueError):
        valid = False
    return {
        "valid": valid,
        "description": "Cash must be less than or equal to Total Assets"
    }