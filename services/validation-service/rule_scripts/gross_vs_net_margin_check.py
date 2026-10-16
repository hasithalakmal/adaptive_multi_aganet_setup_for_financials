def process(*args):
    if len(args) != 2:
        return {"valid": False, "description": "Expected 2 arguments"}
    gross, net = args
    try:
        g = float(gross)
        n = float(net)
    except Exception:
        return {"valid": False, "description": "Non-numeric input"}
    if n <= g:
        return {"valid": True, "description": "Net margin within gross margin"}
    return {"valid": False, "description": "Net margin exceeds gross margin"}