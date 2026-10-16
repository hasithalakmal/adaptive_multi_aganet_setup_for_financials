def process(*args):
    try:
        netinc = float(args[0])
        opinc = float(args[1])
    except Exception:
        return {"valid": False, "description": "Non-numeric input"}
    if netinc <= opinc:
        return {"valid": True, "description": "Net income does not exceed operating income"}
    return {"valid": False, "description": "Net income exceeds operating income"}
