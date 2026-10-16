def process(*args):
    dividends_per_share, eps_basic = args
    try:
        d = float(dividends_per_share)
        e = float(eps_basic)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid numeric inputs"}
    if d > e:
        return {"valid": False, "description": "Dividends per share exceed EPS"}
    return {"valid": True, "description": "Valid"}
