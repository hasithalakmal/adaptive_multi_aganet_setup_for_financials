def process(*args):
    inv, tr, oca, cash, total = args
    try:
        vals = [float(x) for x in (inv, tr, oca, cash, total)]
    except Exception:
        return {"valid": False, "description": "All inputs must be numeric"}
    inv, tr, oca, cash, total = vals
    diff = abs((inv + tr + oca + cash) - total)
    if diff < 1e-6:
        return {"valid": True, "description": "Total current assets matches component sum"}
    return {"valid": False, "description": f"Mismatch: components sum {inv+tr+oca+cash} != total {total}"}
