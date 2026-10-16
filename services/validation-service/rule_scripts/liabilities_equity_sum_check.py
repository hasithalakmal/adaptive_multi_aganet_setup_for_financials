def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    total_liabilities,total_equity,total_assets=args
    try:
        valid=abs((total_liabilities+total_equity)-total_assets)<1e-9
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    return {"valid":valid,"description":"Liabilities plus equity {} total assets".format('equals' if valid else 'does not equal')}