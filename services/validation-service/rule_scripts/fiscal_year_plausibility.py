def process(*args):
    fy = args[0]
    try:
        fy = int(fy)
    except (ValueError, TypeError):
        return {"valid": False, "description": "fiscal_year is not a valid integer"}
    import datetime
    current_year = datetime.datetime.now().year
    if 1900 <= fy <= current_year + 1:
        return {"valid": True, "description": "fiscal_year is within plausible range"}
    return {"valid": False, "description": f"fiscal_year {fy} is outside plausible range [1900, {current_year + 1}]"}