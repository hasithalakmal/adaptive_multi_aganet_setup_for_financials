def process(*args):
    # args: grossprofit, sales
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments: grossprofit, sales"}
    gp, sales = args
    try:
        gp_val = float(gp)
        sales_val = float(sales)
    except Exception:
        return {"valid":False,"description":"Both values must be numeric"}
    if gp_val>sales_val:
        return {"valid":False,"description":"Gross profit exceeds total sales"}
    return {"valid":True,"description":"Gross profit is within sales"}