def process(*args):
    fiscalyearend = args[0] if args else None
    try:
        m = int(fiscalyearend)
        valid = 1 <= m <= 12
        desc = "valid" if valid else "fiscalyearend month must be between 1 and 12"
    except Exception:
        valid = False
        desc = "fiscalyearend must be an integer"
    return {"valid": valid, "description": desc}