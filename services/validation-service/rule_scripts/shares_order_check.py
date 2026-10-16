def process(shares_basic_m, shares_diluted_m):
    if shares_basic_m is None or shares_diluted_m is None:
        return {
            "valid": False,
            "description": "Both shares_basic_m and shares_diluted_m must not be null"
        }
    try:
        basic = float(shares_basic_m)
        diluted = float(shares_diluted_m)
    except (ValueError, TypeError):
        return {
            "valid": False,
            "description": "Input fields must be numeric"
        }
    if diluted >= basic:
        return {"valid": True, "description": "Diluted shares are >= Basic shares"}
    else:
        return {"valid": False, "description": "Diluted shares must be >= Basic shares"}