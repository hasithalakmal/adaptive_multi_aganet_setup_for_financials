def process(headcount):
    try:
        val = int(headcount)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Headcount must be a positive integer"}
    if val <= 0:
        return {"valid": False, "description": "Headcount must be a positive integer"}
    return {"valid": True, "description": "Headcount is a positive integer"}
