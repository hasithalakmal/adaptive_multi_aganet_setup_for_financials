def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"expected 2 arguments"}
    cur,tot=args
    try:
        cur=float(cur);tot=float(tot)
    except Exception:
        return {"valid":False,"description":"both values must be numeric"}
    return {"valid":cur<=tot,"description":"" if cur<=tot else "current_assets exceeds total_assets"}