import math

def process(shares_basic_m, shares_diluted_m):
    try:
        if not isinstance(shares_basic_m, (int, float)) or not isinstance(shares_diluted_m, (int, float)):
            return {"valid": False, "description": "Inputs must be numeric"}
        if math.isnan(shares_basic_m) or math.isnan(shares_diluted_m):
            return {"valid": False, "description": "Inputs must not be NaN"}
        if shares_diluted_m >= shares_basic_m:
            return {"valid": True, "description": "Diluted shares are greater than or equal to basic shares"}
        else:
            return {"valid": False, "description": "Diluted shares must be at least equal to basic shares"}
    except Exception as e:
        return {"valid": False, "description": f"Validation error: {str(e)}"}