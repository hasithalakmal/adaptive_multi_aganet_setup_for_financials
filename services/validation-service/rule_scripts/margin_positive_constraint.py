def process(*args):
    netincome = args[0]
    pe_ratio = args[1]
    if netincome < 0:
        valid = pe_ratio is None
        desc = "PE Ratio must be NULL when Net Income is negative"
    else:
        valid = True
        desc = "No constraint violated"
    return {"valid": bool(valid), "description": desc}