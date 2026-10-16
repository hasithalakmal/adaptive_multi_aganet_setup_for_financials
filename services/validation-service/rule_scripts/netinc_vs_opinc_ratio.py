def process(*args):
    netinc, opinc = args[:2]
    try:
        valid = float(netinc) <= float(opinc)
    except Exception:
        valid = False
    return {"valid": valid, "description": "Net income must be less than or equal to operating income"}