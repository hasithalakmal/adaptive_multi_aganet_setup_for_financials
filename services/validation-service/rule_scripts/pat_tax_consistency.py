def process(*args):
    pbt, tc, pat = args
    if any(v is None for v in (pbt, tc, pat)):
        return {"valid": False, "description": "Missing values"}
    try:
        expected = pbt - tc
        if not (isinstance(expected, (int, float)) and isinstance(pat, (int, float))):
            return {"valid": False, "description": "Values must be numeric"}
        valid = abs(expected - pat) < 1e-9
        desc = "Values match" if valid else f"Mismatch: PBT({pbt}) - Tax({tc}) != PAT({pat})"
        return {"valid": valid, "description": desc}
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid numeric types"}