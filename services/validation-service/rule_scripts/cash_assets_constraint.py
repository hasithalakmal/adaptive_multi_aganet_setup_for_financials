def process(*args):
    cash_usd_m, total_assets_usd_m = args
    try:
        cash = float(cash_usd_m)
        total = float(total_assets_usd_m)
        valid = cash <= total
        description = f"cash_usd_m ({cash}) does not exceed total_assets_usd_m ({total})"
    except (ValueError, TypeError):
        valid = False
        description = "Invalid input: cash_usd_m and total_assets_usd_m must be numeric"
    return {"valid": valid, "description": description}