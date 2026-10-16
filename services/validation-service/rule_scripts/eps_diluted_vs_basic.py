import math

def process(*args):
    def num(v):
        try:
            x = float(v)
            return x
        except (TypeError, ValueError):
            return None
    e_b, e_d = (num(args[0]), num(args[1])) if len(args) >= 2 else (None, None)
    if e_b is None or e_d is None or math.isnan(e_b) or math.isnan(e_d):
        return {"valid": False, "description": "Missing or invalid numeric values"}
    if e_b == 0 and e_d != 0:
        return {"valid": False, "description": "Basic EPS is zero but diluted EPS is not"}
    if e_d > e_b:
        return {"valid": False, "description": f"Diluted EPS ({e_d}) exceeds basic EPS ({e_b})"}
    return {"valid": True, "description": "Diluted EPS is within expected range"}