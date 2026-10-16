def process(*args):
    try:
        nm = float(args[0])
        valid = 0 <= nm <= 100
        desc = "Valid" if valid else "Net margin must be between 0 and 100 percent"
    except Exception:
        valid = False
        desc = "Net margin is not a numeric value"
    return {"valid": valid, "description": desc}
