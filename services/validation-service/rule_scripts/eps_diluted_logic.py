import math

def process(eps_basic, eps_diluted):
    b = eps_basic
    d = eps_diluted

    def is_num(x):
        return isinstance(x, (int, float)) and not isinstance(x, bool)

    if not is_num(b) or not is_num(d):
        return {"valid": False, "description": "Both inputs must be numeric"}
    if math.isnan(b) or math.isnan(d):
        return {"valid": False, "description": "NaN encountered"}

    valid = d <= b + 1e-9
    if valid:
        desc = f"eps_diluted ({d:.4f}) <= eps_basic ({b:.4f})"
    else:
        desc = f"eps_diluted ({d:.4f}) must be <= eps_basic ({b:.4f})"
    return {"valid": bool(valid), "description": desc}