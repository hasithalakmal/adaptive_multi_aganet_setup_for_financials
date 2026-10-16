def process(*args):
    if len(args)!=2:
        return {'valid':False,'description':'Wrong number of arguments'}
    grossprofit,sales=args
    try:
        gp=float(grossprofit)
        s=float(sales)
    except Exception:
        return {'valid':False,'description':'Non-numeric values'}
    if gp<=s:
        return {'valid':True,'description':'Gross profit less than or equal to sales'}
    return {'valid':False,'description':'Gross profit greater than sales'}