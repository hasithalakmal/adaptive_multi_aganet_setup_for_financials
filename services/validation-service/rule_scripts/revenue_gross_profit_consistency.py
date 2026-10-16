def process(*args):
    try:
        revenue, cogs, profit = args
    except Exception:
        return {"valid":False,"description":"Invalid number of arguments"}
    if not all(isinstance(v,(int,float)) for v in (revenue,cogs,profit)):
        return {"valid":False,"description":"All inputs must be numeric"}
    if profit>revenue:
        return {"valid":False,"description":"Profit exceeds revenue"}
    if profit<revenue-cogs:
        return {"valid":False,"description":"Profit less than revenue minus COGS"}
    return {"valid":True,"description":"Gross profit is consistent with revenue and COGS"}