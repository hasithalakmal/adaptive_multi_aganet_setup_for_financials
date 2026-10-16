def process(*args):
    revenue, cogs = args
    try:
        revenue=float(revenue)
        cogs=float(cogs)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    if revenue>=cogs:
        return {"valid":True,"description":"Revenue >= COGS"}
    return {"valid":False,"description":"Revenue < COGS"}