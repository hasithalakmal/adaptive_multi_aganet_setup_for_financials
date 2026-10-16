def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments: total_non_current_assets, total_current_assets"}
    try:
        a,b=map(float,args)
    except Exception:
        return {"valid":False,"description":"Arguments must be numeric"}
    total=a+b
    return {"valid":True,"description":f"Calculated total_assets={total}"}