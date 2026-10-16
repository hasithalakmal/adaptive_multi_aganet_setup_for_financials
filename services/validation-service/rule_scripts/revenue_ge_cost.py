def process(*args):
    revenue, cost = args
    try:
        rev=float(revenue); co=float(cost)
    except Exception:
        return {'valid':False,'description':'Non-numeric values'}
    if rev>=co:
        return {'valid':True,'description':'Revenue >= cost'}
    return {'valid':False,'description':'Revenue less than cost'}