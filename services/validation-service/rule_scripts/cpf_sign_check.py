def process(*args):
    c = args[0] if len(args) > 0 else None
    e = args[1] if len(args) > 1 else None
    if c is None or e is None:
        return {"valid": False, "description": "Missing values"}
    try:
        c = float(c)
        e = float(e)
    except:
        return {"valid": False, "description": "Invalid number formats"}
    if c <= e:
        return {"valid": True, "description": "CF within EBITDA limits"}
    else:
        return {"valid": False, "description": "Operating CF exceeds EBITDA"}