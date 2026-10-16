def process(*args):
    if len(args) != 2:
        return {"valid": False, "description": "Expected 2 arguments: total_non_current_liabilities, total_current_liabilities"}
    try:
        total = float(args[0]) + float(args[1])
    except Exception:
        return {"valid": False, "description": "Arguments must be numeric"}
    return {"valid": True, "description": f"Computed total_liabilities = {total}"}