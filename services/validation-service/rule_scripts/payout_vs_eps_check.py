def process(*args):
    try:
        dps, eps, payout = map(float, args)
    except Exception as e:
        return {"valid": False, "description": f"Invalid input: {e}"}
    if dps > eps:
        return {"valid": False, "description": "dps exceeds eps"}
    if payout > 1:
        return {"valid": False, "description": "payout ratio > 1"}
    return {"valid": True, "description": "All checks passed"}