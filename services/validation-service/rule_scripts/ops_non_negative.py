def process(*args):
    val = args[0]
    if val is None or not isinstance(val,(int,float)):
        return {"valid": False, "description": "Operating expenses is not a valid number"}
    if val < 0:
        return {"valid": False, "description": "Operating expenses must not be negative"}
    return {"valid": True, "description": "Operating expenses is non-negative"}