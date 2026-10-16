def process(*args):
    ev_ebitda, ebitda = args[:2]
    try:
        ev = float(ev_ebitda)
    except Exception:
        return {"valid": False, "description": "ev_ebitda not a number"}
    if ev <= 0 or ev > 30:
        return {"valid": False, "description": "ev_ebitda out of typical range (0-30)"}
    if ebitda is not None:
        try:
            eb = float(ebitda)
        except Exception:
            return {"valid": False, "description": "ebitda not a number"}
        if eb <= 0:
            return {"valid": False, "description": "ebitda must be positive"}
    return {"valid": True, "description": "ev_ebitda within expected bounds"}
