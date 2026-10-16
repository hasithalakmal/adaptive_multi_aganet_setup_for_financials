def process(*args):
    try:
        total_liabilities, shareholders_equity = args
        tl = float(total_liabilities)
        se = float(shareholders_equity)
    except Exception:
        return {"valid": False, "description": "non‑numeric values"}
    if se == 0:
        return {"valid": False, "description": "shareholders equity zero"}
    ratio = tl / se
    if 0 <= ratio <= 10:
        return {"valid": True, "description": "ratio within range"}
    return {"valid": False, "description": "ratio out of range"}
