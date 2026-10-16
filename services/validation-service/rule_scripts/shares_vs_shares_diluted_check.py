def process(*args):
    if len(args) < 2:
        return {"valid": False, "description": "Insufficient arguments"}
    basic, diluted = args[0], args[1]
    try:
        basic_val = float(basic) if basic is not None else None
        diluted_val = float(diluted) if diluted is not None else None
    except Exception:
        return {"valid": False, "description": "Non-numeric input"}
    if basic_val is None or diluted_val is None:
        return {"valid": False, "description": "Missing share values"}
    if diluted_val >= basic_val:
        return {"valid": True, "description": "Diluted shares are >= basic shares"}
    return {"valid": False, "description": "Diluted shares less than basic shares"}
