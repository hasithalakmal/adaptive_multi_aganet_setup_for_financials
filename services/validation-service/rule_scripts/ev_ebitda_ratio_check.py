def process(*args):
    ev_ebitda, ebitda = args
    try:
        ev = float(ev_ebitda)
        eb = float(ebitda)
    except Exception:
        return {"valid": False, "description": "non‑numeric values"}
    if eb == 0:
        return {"valid": False, "description": "EBITDA zero"}
    ratio = ev / eb
    if 0 <= ratio <= 200:
        return {"valid": True, "description": "ratio OK"}
    return {"valid": False, "description": f"ratio {ratio:.2f} out of range"}