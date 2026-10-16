def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments"}
    profit, turnover = args
    try:
        profit=float(profit); turnover=float(turnover)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    if turnover==0:
        return {"valid":False,"description":"Turnover cannot be zero"}
    margin=profit/turnover
    valid=0<=margin<=1
    desc="Profit margin {:.2%}".format(margin) if valid else "Margin out of bounds"
    return {"valid":valid,"description":desc}