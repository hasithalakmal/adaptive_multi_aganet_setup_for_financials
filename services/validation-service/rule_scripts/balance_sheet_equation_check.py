def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    total_assets,total_liabilities,total_equity=args
    try:
        valid=abs(float(total_assets)-(float(total_liabilities)+float(total_equity)))<1e-6
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    desc="Balance sheet equation holds" if valid else "Assets do not equal liabilities plus equity"
    return {"valid":valid,"description":desc}
