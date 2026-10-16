def process(*args):
    val = args[0]
    if isinstance(val, bool):
        return {"valid": False, "description": "Not a positive integer"}
    if not isinstance(val, int) or isinstance(val, bool):
        return {"valid": False, "description": "Not an integer"}
    if val <= 0:
        return {"valid": False, "description": "Must be positive"}
    return {"valid": True, "description": "Positive integer"}