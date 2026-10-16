def process(*args):
    revenue, cogs = args
    try:
        rev=float(revenue)
        c=float(cogs)
    except Exception:
        return {'valid':False,'description':'Inputs must be numbers'}
    if rev>=c:
        return {'valid':True,'description':'Valid'}
    return {'valid':False,'description':'revenue less than cost of goods'}