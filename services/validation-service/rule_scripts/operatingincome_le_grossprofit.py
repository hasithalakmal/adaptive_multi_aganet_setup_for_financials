def process(*args):
    try:
        op, gp = args[0], args[1]
        if not isinstance(op, (int, float)) or not isinstance(gp, (int, float)):
            return {"valid": False, "description": "operatingincome and grossprofit must be numbers"}
        if op <= gp:
            return {"valid": True, "description": "Operating income is less than or equal to gross profit"}
        else:
            return {"valid": False, "description": "Operating income exceeds gross profit"}
    except Exception:
        return {"valid": False, "description": "Invalid inputs"}
