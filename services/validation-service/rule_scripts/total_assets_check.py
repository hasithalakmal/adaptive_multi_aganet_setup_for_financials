def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments"}
    a,b=args
    try:
        total=a+b
    except Exception:
        return {"valid":False,"description":"Non-numeric inputs"}
    return {"valid":True,"description":f"total_assets should be {total}"}