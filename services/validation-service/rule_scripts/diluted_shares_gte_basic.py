def process(shares_diluted_m, shares_basic_m):
    try:
        v1 = float(shares_diluted_m)
        v2 = float(shares_basic_m)
    except (ValueError, TypeError):
        return {"valid": True, "description": "No valid numeric data provided"}
    
    if v1 >= v2:
        return {"valid": True, "description": "Diluted share count is greater than or equal to basic share count"}
    else:
        return {"valid": False, "description": "Diluted share count is less than basic share count"}