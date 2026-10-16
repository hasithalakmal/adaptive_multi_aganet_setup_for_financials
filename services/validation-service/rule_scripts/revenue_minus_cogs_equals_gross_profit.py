def process(*args):
    if len(args)!=3:return{"valid":False,"description":"incorrect number of arguments"}
    rev,cogs,gross=args
    try:
        rev=float(rev);cogs=float(cogs);gross=float(gross)
    except Exception:
        return{"valid":False,"description":"non‑numeric values"}
    if abs((rev-cogs)-gross)>1e-6:
        return{"valid":False,"description":"revenue minus COGS does not equal gross profit"}
    return{"valid":True,"description":"check passed"}