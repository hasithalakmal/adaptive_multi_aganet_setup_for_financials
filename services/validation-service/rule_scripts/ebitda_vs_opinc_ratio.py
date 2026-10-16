def process(*args):
    ebitda, opinc = args[:2]
    try:
        valid = float(ebitda) >= float(opinc)
    except Exception:
        valid = False
    return {"valid": valid, "description": "EBITDA should be greater than or equal to operating income"}