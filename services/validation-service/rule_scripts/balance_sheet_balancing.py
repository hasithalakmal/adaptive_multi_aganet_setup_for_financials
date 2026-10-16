def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    total_assets,total_liabilities,total_equity=args
    try:
        ta=float(total_assets); tl=float(total_liabilities); te=float(total_equity)
    except Exception as e:
        return {"valid":False,"description":f"Non-numeric input: {e}"}
    if abs(ta-(tl+te))<1e-6:
        return {"valid":True,"description":"Balance sheet balances"}
    return {"valid":False,"description":f"Assets ({ta}) != Liabilities+Equity ({tl+te})"}