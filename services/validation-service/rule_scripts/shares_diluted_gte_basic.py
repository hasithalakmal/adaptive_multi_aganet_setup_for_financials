def process(shares_diluted_m, shares_basic_m):
    if shares_diluted_m is None or shares_basic_m is None:
        return {"valid": False, "description": "Missing values: shares_diluted_m or shares_basic_m is None."}
    try:
        diluted = float(shares_diluted_m)
        basic = float(shares_basic_m)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Non-numeric inputs for shares_diluted_m or shares_basic_m."}
    valid = diluted >= basic
    if valid:
        return {"valid": True, "description": f"Diluted ({diluted}) >= basic ({basic})."}
    return {"valid": False, "description": f"Diluted ({diluted}) < basic ({basic})."}