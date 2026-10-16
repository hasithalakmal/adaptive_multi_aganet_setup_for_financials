def process(total_assets, intangible_assets, tangible_assets, current_assets):
    try:
        total = float(total_assets)
        sum_assets = float(intangible_assets) + float(tangible_assets) + float(current_assets)
        valid = abs(total - sum_assets) < 1e-6
    except (TypeError, ValueError):
        valid = False
    return {"valid": valid, "description": "Total assets match sum of components"}