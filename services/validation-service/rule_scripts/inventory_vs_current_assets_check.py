def process(*args):
    inv, cur = args[:2]
    try:
        inv = float(inv)
        cur = float(cur)
    except Exception:
        return {"valid": False, "description": "Inputs must be numeric"}
    if inv <= cur:
        return {"valid": True, "description": "Inventory is within current assets"}
    return {"valid": False, "description": "Inventory exceeds current assets"}