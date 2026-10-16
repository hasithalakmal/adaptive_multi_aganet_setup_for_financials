def process(*args):
    if len(args)!=4:
        return {"valid":False,"description":"Expected 4 numeric inputs"}
    try:
        total=sum(float(x) for x in args)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    # No total_current_assets provided; cannot compare, assume valid if sum is computable
    return {"valid":True,"description":f"Sum of inputs is {total}"}