def process(*args):
    opinc, rev = args
    valid = True
    desc = ""
    try:
        if float(opinc) > float(rev):
            valid = False
            desc = "Operating income exceeds revenue"
    except Exception:
        valid = False
        desc = "Invalid numeric values"
    return {"valid": valid, "description": desc}