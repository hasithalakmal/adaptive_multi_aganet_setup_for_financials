def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments"}
    opinc,grossp=args
    try:
        ok=opinc<=grossp
    except Exception:
        return {"valid":False,"description":"Non-numeric inputs"}
    return {"valid":ok,"description":"Operating income must be <= gross profit"}