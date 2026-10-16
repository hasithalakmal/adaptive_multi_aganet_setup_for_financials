import math
def process(*args):
    def is_valid_number(v):
        return v is not None and isinstance(v, (int, float)) and math.isfinite(v)
    if len(args) != 3:
        return {"valid": False, "description": "Expected 3 arguments"}
    ebit, pre_tax, interest = args
    if not all(is_valid_number(x) for x in (ebit, pre_tax, interest)):
        return {"valid": False, "description": "Invalid or missing values"}
    tol = 1e-6
    diff = abs(ebit - (pre_tax + interest))
    valid = diff <= tol
    if valid:
        msg = f"Values are consistent: EBIT={ebit}, PreTax={pre_tax}, Interest={interest}"
    else:
        msg = f"Mismatch: EBIT={ebit} vs PreTax+Interest={pre_tax + interest} (diff={diff:.6f})"
    return {"valid": valid, "description": msg}