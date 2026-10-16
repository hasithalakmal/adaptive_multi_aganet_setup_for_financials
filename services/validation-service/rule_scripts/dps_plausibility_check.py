import math

def process(eps_basic, dps):
    if not isinstance(dps, (int, float)) or not math.isfinite(dps):
        return {"valid": False, "description": "DPS is not finite or not numeric"}
    if dps < 0:
        return {"valid": False, "description": "DPS is negative"}
    if eps_basic != 0:
        if eps_basic > 0 and not (0 <= eps_basic < 1):
            ratio = dps / eps_basic
            if ratio > 1.0:
                return {"valid": False, "description": f"DPS ({dps}) exceeds EPS ({eps_basic}) significantly"}
    return {"valid": True, "description": "DPS is plausible relative to EPS"}