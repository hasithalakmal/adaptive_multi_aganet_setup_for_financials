def process(*args):
    try:
        turnover = float(args[0])
        gross_earnings = float(args[1])
    except (ValueError, TypeError):
        return {
            "valid": False,
            "description": "Input fields must be numeric for comparison"
        }
    
    is_valid = turnover >= gross_earnings
    
    if not is_valid:
        description = "Turnover must be greater than or equal to gross earnings"
    else:
        description = "Turnover valid against gross earnings"
    
    return {
        "valid": is_valid,
        "description": description
    }