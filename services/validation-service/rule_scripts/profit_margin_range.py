def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments"}
    profit, turnover = args
    try:
        profit=float(profit); turnover=float(turnover)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    if turnover==0:
        return {"valid":False,"description":"Turnover zero leads to undefined margin"}
    margin=profit/turnover
    if 0<=margin<=1:
        return {"valid":True,"description":"Margin within 0‑100%"}
    return {"valid":False,"description":"Margin out of range (0‑100%)"}