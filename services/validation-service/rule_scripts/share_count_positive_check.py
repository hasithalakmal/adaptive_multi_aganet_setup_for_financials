def process(*args):
    shares_basic_m, shares_diluted_m = args
    valid = True
    desc = ""
    if shares_basic_m <= 0:
        valid = False
        desc = "shares_basic_m must be >0"
    elif shares_diluted_m <= 0:
        valid = False
        desc = "shares_diluted_m must be >0"
    if not desc:
        desc = "valid"
    return {"valid": valid, "description": desc}}