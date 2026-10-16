def process(*args):
    try:
        net, op = args
        if isinstance(net, (int,float)) and isinstance(op, (int,float)):
            return {"valid": net <= op, "description": "netincome <= operatingincome"}
    except Exception:
        pass
    return {"valid": False, "description": "invalid input"}