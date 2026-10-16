def process(*args):
    if len(args)!=3:
        return {'valid':False,'description':'Invalid number of arguments'}
    revenue,cogs,sga=args
    try:
        rev=float(revenue); cogs=float(cogs); sga=float(sga)
    except Exception:
        return {'valid':False,'description':'Non-numeric value'}
    if rev>cogs+sga:
        return {'valid':True,'description':'Revenue exceeds COGS+SGA'}
    else:
        return {'valid':False,'description':'Revenue does not exceed COGS+SGA'}