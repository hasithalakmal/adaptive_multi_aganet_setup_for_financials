def process(tangible_assets, intangible_assets):
    if tangible_assets is None or intangible_assets is None:
        return {"valid": False, "description": "Input fields are None."}
    if not isinstance(tangible_assets, (int, float)) or not isinstance(intangible_assets, (int, float)):
        return {"valid": False, "description": "Input fields must be numeric."}
    total = tangible_assets + intangible_assets
    if tangible_assets <= total:
        return {"valid": True, "description": f"Tangible assets ({tangible_assets}) is less than or equal to the sum ({total})."}
    else:
        return {"valid": False, "description": f"Tangible assets ({tangible_assets}) is greater than the sum ({total})."}
