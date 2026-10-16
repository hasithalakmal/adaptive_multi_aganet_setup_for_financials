def process(*args):
    cash, current = args
    try:
        c = float(cash)
        ca = float(current)
    except Exception:
        return {"valid": False, "description": "Inputs must be numeric"}
    if c <= ca:
        return {"valid": True, "description": "Cash and equivalents is within limits"}
    else:
        return {"valid": False, "description": "Cash and equivalents exceeds current assets"}
