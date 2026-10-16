def process(*args):
    if not args:
        return {"valid": False, "description": "Missing input"}
    ce = args[0]
    try:
        val = float(ce)
        valid = val >= 0
    except:
        valid = False
    desc = "Capital expenditure must be non-negative" if not valid else "Capital expenditure is valid"
    return {"valid": valid, "description": desc}