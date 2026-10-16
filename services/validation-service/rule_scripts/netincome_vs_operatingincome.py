def process(*args):
    if len(args) < 2:
        return {"valid": False, "description": "Insufficient arguments"}
    net, op = args[0], args[1]
    try:
        net_val = float(net)
        op_val = float(op)
    except Exception:
        return {"valid": False, "description": "Non-numeric values"}
    if net_val <= op_val:
        return {"valid": True, "description": "Net income is within operating income"}
    return {"valid": False, "description": "Net income exceeds operating income"}