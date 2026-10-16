def process(*args):
    opinc, ebitda = args
    try:
        valid = float(ebitda) <= float(opinc)
    except Exception:
        return {"valid": False, "description": "Invalid numeric values"}
    desc = "EBITDA is within margin" if valid else "EBITDA exceeds operating income"
    return {"valid": valid, "description": desc}