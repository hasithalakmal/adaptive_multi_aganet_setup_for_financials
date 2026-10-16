def process(intangible_assets, tangible_assets, total_assets):
    try:
        valid = abs((intangible_assets + tangible_assets) - total_assets) < 1e-9
        desc = "Assets check: intangible + tangible equals total" if valid else f"Mismatch: {intangible_assets + tangible_assets} != {total_assets}"
    except (TypeError, ValueError):
        valid, desc = False, "Invalid input data"
    return {"valid": valid, "description": desc}