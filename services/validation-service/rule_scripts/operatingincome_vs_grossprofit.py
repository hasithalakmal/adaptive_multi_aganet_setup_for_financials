def process(*args):
    if len(args) != 2:
        return {"valid": False, "description": "Expected 2 arguments"}
    try:
        op, gp = float(args[0]), float(args[1])
    except Exception:
        return {"valid": False, "description": "Non-numeric input"}
    if op <= gp:
        return {"valid": True, "description": "Operating income is not greater than gross profit"}
    return {"valid": False, "description": "Operating income exceeds gross profit"}