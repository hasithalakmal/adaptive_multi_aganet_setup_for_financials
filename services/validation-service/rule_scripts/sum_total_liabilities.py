def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments: non_current, current, total_liabilities"}
    nc, c, total = args
    try:
        valid = (float(nc)+float(c))==float(total)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    return {"valid":valid,"description":"total_liabilities {} sum of components".format('matches' if valid else 'does not match')}