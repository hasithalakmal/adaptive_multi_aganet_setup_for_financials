import math

def process(*args):
    cl, tl = args
    def is_num(x):
        try:
            return isinstance(x, (int, float)) and (not isinstance(x, float) or math.isfinite(x))
        except Exception:
            return False
    if not is_num(cl) or not is_num(tl):
        return {"valid": False, "description": "Inputs must be finite numbers."}
    if cl > tl:
        return {"valid": False, "description": "Current Liabilities must be <= Total Liabilities."}
    return {"valid": True, "description": "Current Liabilities within Total Liabilities."}