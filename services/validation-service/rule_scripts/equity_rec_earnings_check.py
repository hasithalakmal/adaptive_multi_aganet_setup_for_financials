def process(*args):
    retained_earnings, shareholders_equity = args[0], args[1]
    
    try:
        re_val = float(retained_earnings) if retained_earnings is not None else 0.0
        se_val = float(shareholders_equity) if shareholders_equity is not None else 0.0
    except (ValueError, TypeError):
        return {"valid": False, "description": "Could not convert inputs to numeric values."}

    if re_val > se_val:
        return {"valid": False, "description": f"Retained earnings ({re_val}) is greater than shareholders equity ({se_val})."}
    else:
        return {"valid": True, "description": "Retained earnings is not greater than shareholders equity."}