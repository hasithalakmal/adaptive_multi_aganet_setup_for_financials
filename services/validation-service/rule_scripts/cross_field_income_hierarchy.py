import math

def process(*args):
    sales, gp, oi, ebitda = args
    def is_valid_num(x):
        return isinstance(x, (int, float)) and not (isinstance(x, float) and math.isnan(x))
    if not all(is_valid_num(x) for x in [sales, gp, oi, ebitda]):
        return {"valid": False, "description": "All fields must be valid numeric values."}
    # Allow small tolerance for floating point
    tol = 1e-6
    if gp > sales + tol:
        return {"valid": False, "description": "Gross Profit cannot exceed Sales."}
    if oi > gp + tol:
        return {"valid": False, "description": "Operating Income cannot exceed Gross Profit."}
    if ebitda < oi - tol:
        return {"valid": False, "description": "EBITDA cannot be less than Operating Income."}
    return {"valid": True, "description": "Financial hierarchy checks passed."}