def process(total_assets, intangible_assets, tangible_assets):
    if total_assets < 0 or intangible_assets < 0 or tangible_assets < 0:
        return {"valid": False, "description": "Asset values must be non-negative"}
    component_sum = intangible_assets + tangible_assets
    if component_sum <= total_assets:
        return {"valid": True, "description": "Intangible + tangible assets do not exceed total assets"}
    return {"valid": False, "description": f"Intangible + tangible assets ({component_sum}) exceed total assets ({total_assets})"}