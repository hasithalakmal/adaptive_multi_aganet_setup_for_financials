def process(*args):
    capex = args[0]
    if capex is None:
        return {"valid": False, "description": "Capital expenditure is null"}
    if not isinstance(capex, (int, float)):
        return {"valid": False, "description": "Capital expenditure is not numeric"}
    if capex < 0:
        return {"valid": False, "description": f"Capital expenditure is negative: {capex}"}
    return {"valid": True, "description": f"Capital expenditure is non-negative: {capex}"}