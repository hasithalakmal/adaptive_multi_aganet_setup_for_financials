def process(*args):
    try:
        basic, diluted = args[:2]
        basic = float(basic)
        diluted = float(diluted)
    except Exception:
        return {"valid": False, "description": "Invalid numeric inputs"}
    if diluted >= basic:
        return {"valid": True, "description": "Diluted shares are >= basic shares"}
    return {"valid": False, "description": "Diluted shares less than basic shares"}