import math

def process(ev_ebitda):
    if ev_ebitda is None or ev_ebitda != ev_ebitda or isinstance(ev_ebitda, (list, dict)):
        return {"valid": False, "description": "Invalid or missing ev_ebitda input"}
    try:
        ratio = float(ev_ebitda)
    except Exception:
        return {"valid": False, "description": "ev_ebitda cannot be converted to a number"}
    if math.isinf(ratio) or math.isnan(ratio):
        return {"valid": False, "description": "ev_ebitda is not finite"}
    if 1 <= ratio <= 100:
        return {"valid": True, "description": "ev_ebitda is within plausible range"}
    return {"valid": False, "description": "ev_ebitda is outside plausible range"}