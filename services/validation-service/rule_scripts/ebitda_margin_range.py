import math
def process(*args):
    e, r = args
    try:
        e, r = float(e), float(r)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Non-numeric EBITDA or revenue"}
    if math.isnan(e) or math.isnan(r) or r == 0:
        return {"valid": False, "description": "Invalid or zero revenue"}
    m = e / r * 100.0
    if -150.0 <= m <= 150.0:
        return {"valid": True, "description": f"EBITDA margin {m:.1f}% within [-150%, 150%]"}
    return {"valid": False, "description": f"EBITDA margin {m:.1f}% outside [-150%, 150%]"}