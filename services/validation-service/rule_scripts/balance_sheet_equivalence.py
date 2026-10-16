def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"incorrect number of arguments"}
    total_liabilities,total_equity=args
    try:
        tl=float(total_liabilities)
        te=float(total_equity)
    except Exception:
        return {"valid":False,"description":"inputs must be numeric"}
    total_assets=tl+te
    return {"valid":True,"description":f"total_assets computed as {total_assets}"}