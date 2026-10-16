def process(*args):
    turnover = args[0] if args else None
    if turnover is None:
        return {"valid": False, "description": "Turnover is missing"}
    try:
        t = float(turnover)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Turnover is not a number"}
    valid = t > 0
    desc = "Turnover is positive" if valid else "Turnover must be greater than zero"
    return {"valid": valid, "description": desc}