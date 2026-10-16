def process(*args):
    grossp, rev = args
    if not isinstance(grossp, (int, float)) or not isinstance(rev, (int, float)):
        return {"valid": False, "description": "Inputs must be numeric"}
    if rev == 0:
        return {"valid": False, "description": "Revenue cannot be zero"}
    if grossp > rev:
        return {"valid": False, "description": "Gross profit exceeds revenue"}
    ratio = grossp / rev
    if not (0 <= ratio <= 1):
        return {"valid": False, "description": "Gross profit margin out of bounds"}
    return {"valid": True, "description": "Gross profit ratio is valid"}