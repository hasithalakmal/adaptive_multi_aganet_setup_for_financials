def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    total_assets,total_liabilities,total_equity=args
    try:
        valid=abs(total_assets-(total_liabilities+total_equity))<1e-9
    except Exception:
        return {"valid":False,"description":"Non-numeric inputs"}
    return {"valid":valid,"description":"total_assets {} total_liabilities+total_equity".format('equals' if valid else 'does not equal')}