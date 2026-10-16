import math

def process(*args):
    eps_diluted, eps_basic = args
    try:
        d = float(eps_diluted)
        b = float(eps_basic)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Inputs must be numeric"}
    if math.isnan(d) or math.isnan(b):
        return {"valid": False, "description": "Inputs cannot be NaN"}
    valid = d <= b
    return {"valid": valid, "description": ("Diluted EPS <= Basic EPS" if valid else f"Diluted EPS ({d}) exceeds Basic EPS ({b})")}