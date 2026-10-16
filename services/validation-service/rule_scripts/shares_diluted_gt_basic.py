def process(shares_basic_m, shares_diluted_m):
    try:
        basic = float(shares_basic_m)
        diluted = float(shares_diluted_m)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid input: both fields must be numeric"}
    
    if diluted >= basic:
        return {"valid": True, "description": f"Diluted shares ({diluted}) are greater than or equal to basic shares ({basic})"}
    else:
        return {"valid": False, "description": f"Diluted shares ({diluted}) are less than basic shares ({basic})"}