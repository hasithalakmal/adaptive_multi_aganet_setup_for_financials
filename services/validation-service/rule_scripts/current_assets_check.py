def process(*args):
    # expect four numeric component values
    if len(args)!=4:
        return {"valid":False,"description":"Expected 4 arguments: inventories, trade_receivables, other_current_assets, cash_and_cash_equivalents"}
    try:
        total=sum(float(x) for x in args)
    except Exception:
        return {"valid":False,"description":"All inputs must be numeric"}
    # No external total provided, so validation is limited to numeric check
    return {"valid":True,"description":f"Sum of components = {total}"}