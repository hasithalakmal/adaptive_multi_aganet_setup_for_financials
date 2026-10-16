def process(*args):
    inv, total = args
    try:
        inv = float(inv)
        total = float(total)
    except Exception:
        return {"valid": False, "description": "Invalid numeric inputs"}
    if total <= 0:
        return {"valid": False, "description": "Total assets must be positive"}
    ratio = inv / total
    if inv > total:
        return {"valid": False, "description": "Inventory exceeds total assets"}
    if ratio >= 0.3:
        return {"valid": False, "description": f"Inventory ratio {ratio:.2%} exceeds 30%"}
    return {"valid": True, "description": "Inventory within acceptable range"}