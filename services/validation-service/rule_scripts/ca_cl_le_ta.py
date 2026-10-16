def process(*args):
    ca, ta = args
    if ca is None or ta is None:
        return {"valid": True, "description": "Missing values skipped."}
    valid = float(ca) <= float(ta)
    desc = f"Current Assets ({ca} <= {ta}) is {'valid' if valid else 'invalid'}"
    return {"valid": valid, "description": desc}