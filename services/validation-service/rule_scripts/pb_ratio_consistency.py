def process(pb_ratio):
    if pb_ratio is None:
        return {"valid": False, "description": "PB Ratio is missing"}
    try:
        pb = float(pb_ratio)
    except (ValueError, TypeError):
        return {"valid": False, "description": "PB Ratio is not a valid number"}
    if pb < 0:
        return {"valid": False, "description": "PB Ratio is non-positive"}
    if pb > 1000:
        return {"valid": False, "description": "PB Ratio is an extreme outlier (> 1000)"}
    return {"valid": True, "description": "PB Ratio is valid"}