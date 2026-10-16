def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    gross, sga, profit=args
    try:
        expected=gross-sga
    except Exception:
        return {"valid":False,"description":"Non-numeric inputs"}
    if abs(expected-profit)<=1e-6:
        return {"valid":True,"description":"Profit matches calculation"}
    return {"valid":False,"description":f"Expected {expected}, got {profit}"}