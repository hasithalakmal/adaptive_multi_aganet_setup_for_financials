def process(*args):
    dps = args[0]
    if isinstance(dps, (int, float)) and not isinstance(dps, bool):
        valid = dps >= 0
        desc = "dividends_per_share is non-negative" if valid else "dividends_per_share is negative"
    else:
        valid = False
        desc = "dividends_per_share is not a number"
    return {"valid": valid, "description": desc}
