def process(*args):
    ebit = args[0] if args else None
    if ebit is None:
        return {"valid": False, "description": "Missing EBIT data"}
    if not isinstance(ebit, (int, float)) or isinstance(ebit, bool):
        return {"valid": False, "description": "EBIT is not numeric"}
    if ebit < 0:
        return {"valid": False, "description": "EBIT is negative"}
    return {"valid": True, "description": "EBIT is non-negative"}