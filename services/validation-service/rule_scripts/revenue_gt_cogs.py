def process(*args):
    rev, cogs = args
    try:
        rev=float(rev); cogs=float(cogs)
    except Exception:
        return {"valid":False,"description":"invalid numeric input"}
    if rev>=cogs:
        return {"valid":True,"description":"revenue >= COGS"}
    else:
        return {"valid":False,"description":"revenue < COGS"}