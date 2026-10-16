def process(total_assets, intangible_assets, tangible_assets):
    ta = float(total_assets or 0)
    ia = float(intangible_assets or 0)
    ta2 = float(tangible_assets or 0)
    mismatch = abs((ia + ta2) - ta) > max(1.0, 0.01 * abs(ta))
    if not mismatch:
        return {"valid": True, "description": "Intangible + Tangible assets equal Total Assets."}
    other = ta - ia - ta2
    if other < 0:
        return {"valid": False, "description": f"Intangible ({ia}) + Tangible ({ta2}) exceeds Total Assets ({ta})."}
    return {"valid": False, "description": f"Current Assets or other items ({other}) not fully included in Intangible/Tangible sum."}