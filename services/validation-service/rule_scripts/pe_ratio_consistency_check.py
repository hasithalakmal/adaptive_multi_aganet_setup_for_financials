def process(*args):
    pe, eps, marketcap = args
    tol = 0.05
    try:
        if eps and eps != 0:
            expected = marketcap/(eps)
            # if shares outstanding not given, use marketcap/eps as proxy
            valid = abs(pe-expected)/expected <= tol
        else:
            valid = True
    except Exception:
        valid = False
    return {"valid": valid, "description": "pe_ratio consistency check"}