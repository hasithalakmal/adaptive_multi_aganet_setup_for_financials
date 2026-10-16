def process(*args):
    rev, grossp = args
    try:
        rev = float(rev)
        grossp = float(grossp)
    except Exception:
        return {"valid": False, "description": "Inputs must be numbers"}
    if grossp < 0:
        return {"valid": False, "description": "grossp negative"}
    if grossp > rev:
        return {"valid": False, "description": "grossp exceeds rev"}
    return {"valid": True, "description": "grossp within bounds"}
