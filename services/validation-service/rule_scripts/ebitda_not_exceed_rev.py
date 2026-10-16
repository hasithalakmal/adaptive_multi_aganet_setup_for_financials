def process(*args):
    ebitda, rev = args
    try:
        valid = float(ebitda) <= float(rev)
    except Exception:
        return {"valid": False, "description": "Invalid numeric inputs"}
    desc = "EBITDA does not exceed Revenue" if valid else "EBITDA exceeds Revenue"
    return {"valid": valid, "description": desc}