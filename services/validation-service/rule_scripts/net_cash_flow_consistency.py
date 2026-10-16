def process(*args):
    net, op, inv, fin = args
    try:
        total = float(op) + float(inv) + float(fin)
        net_val = float(net)
        valid = abs(net_val - total) < 1e-6
    except Exception:
        return {"valid": False, "description": "Invalid numeric values"}
    desc = "net_change_in_cash matches components" if valid else "net_change_in_cash does not match sum of components"
    return {"valid": valid, "description": desc}
