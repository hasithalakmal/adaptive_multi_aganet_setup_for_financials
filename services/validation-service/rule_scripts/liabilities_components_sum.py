def process(*args):
    tncl, tcl, tl = args
    try:
        valid = float(tncl) + float(tcl) == float(tl)
    except Exception:
        return {"valid":False,"description":"Invalid numeric inputs"}
    desc = "total_liabilities matches sum" if valid else "total_liabilities does not match sum"
    return {"valid":valid,"description":desc}