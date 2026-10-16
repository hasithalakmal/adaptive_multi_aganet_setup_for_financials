def process(*args):
    rev, grossp = args
    try:
        rev_val = float(rev)
        grossp_val = float(grossp)
    except Exception:
        return {"valid": False, "description": "non numeric input"}
    valid = rev_val >= grossp_val
    desc = "valid" if valid else "gross profit exceeds revenue"
    return {"valid": valid, "description": desc}}
