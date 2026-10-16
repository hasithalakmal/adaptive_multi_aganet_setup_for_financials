def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    rev,cog,gp=args
    try:
        rev=float(rev); cog=float(cog); gp=float(gp)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    expected=rev-cog
    if abs(gp-expected)<1e-6:
        return {"valid":True,"description":"Gross profit matches calculation"}
    return {"valid":False,"description":f"Gross profit {gp} != revenue {rev} - COGS {cog} ({expected})"}