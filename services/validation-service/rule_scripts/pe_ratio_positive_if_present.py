def process(*args):
    pe_ratio=args[0]
    if pe_ratio is None:
        return {"valid":True,"description":"pe_ratio absent, validation passes"}
    try:
        val=float(pe_ratio)
    except Exception:
        return {"valid":False,"description":"pe_ratio not numeric"}
    if val>0:
        return {"valid":True,"description":"pe_ratio is positive"}
    return {"valid":False,"description":"pe_ratio is not positive"}