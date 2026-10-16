def process(*args):
    gp, rev = args
    try:
        valid = float(gp) <= float(rev)
    except Exception:
        return {"valid": False, "description": "Invalid numeric inputs"}
    desc = "gross_profit_m_usd exceeds revenue_m_usd" if not valid else "OK"
    return {"valid": valid, "description": desc}