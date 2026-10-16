def process(*args):
    grossprofit = args[0]
    operatingincome = args[1]
    try:
        if not isinstance(grossprofit, (int, float)) or not isinstance(operatingincome, (int, float)):
            return {"valid": False, "description": "Inputs must be numeric"}
        valid = operatingincome <= grossprofit
        desc = "Operating income is within range of gross profit" if valid else "Operating income exceeds gross profit"
        return {"valid": valid, "description": desc}
    except Exception as e:
        return {"valid": False, "description": f"Error: {str(e)}"}