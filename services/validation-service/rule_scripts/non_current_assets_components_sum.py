def process(*args):
    if len(args) != 7:
        return {"valid": False, "description": "Expected 7 arguments"}
    *components, total = args
    try:
        comp_sum = sum(float(x) for x in components)
        total_val = float(total)
    except Exception:
        return {"valid": False, "description": "Non-numeric input"}
    if abs(comp_sum - total_val) < 1e-6:
        return {"valid": True, "description": "Sum matches total"}
    return {"valid": False, "description": f"Sum {comp_sum} != total {total_val}"}