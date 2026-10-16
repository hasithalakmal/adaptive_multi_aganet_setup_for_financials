def process(*args):
    marketcap, eps, pe_ratio = args
    if pe_ratio is None:
        return {"valid": True, "description": "pe_ratio is None"}
    if eps == 0:
        return {"valid": False, "description": "EPS is zero, division undefined"}
    calc = marketcap/eps
    if abs(calc-pe_ratio)<=1e-6:
        return {"valid": True, "description": "pe_ratio matches calculation"}
    return {"valid": False, "description": f"pe_ratio {pe_ratio} does not match marketcap/eps {calc}"}}
