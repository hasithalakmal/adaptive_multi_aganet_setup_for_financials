def process(*args):
    net, ops, inv, fin = args
    try:
        net, ops, inv, fin = map(float, (net, ops, inv, fin))
    except Exception:
        return {"valid": False, "description": "All inputs must be numeric"}
    tolerance = 1e-2
    diff = net - (ops + inv + fin)
    if abs(diff) <= tolerance:
        return {"valid": True, "description": "Net change in cash matches sum of components within tolerance"}
    return {"valid": False, "description": f"Net change mismatch: {net} vs {ops+inv+fin} (diff {diff})"}