def process(*args):
    try:
        v = float(args[0])
    except (TypeError, ValueError):
        return {"valid": False, "description": "equity_m_usd is not a valid number"}
    if v >= 0:
        return {"valid": True, "description": f"equity_m_usd is non-negative ({v})"}
    else:
        return {"valid": False, "description": f"equity_m_usd is negative ({v}), indicating potential insolvency"}