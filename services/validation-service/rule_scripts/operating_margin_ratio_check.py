def process(*args):
    profit, turnover = args[:2]
    try:
        ratio = profit/turnover if turnover else None
    except Exception:
        ratio = None
    if ratio is None:
        return {"valid": False, "description": "Turnover is zero or invalid"}
    if -0.5 <= ratio <= 0.5:
        return {"valid": True, "description": f"Ratio {ratio:.3f} within acceptable range"}
    return {"valid": False, "description": f"Ratio {ratio:.3f} out of range"}