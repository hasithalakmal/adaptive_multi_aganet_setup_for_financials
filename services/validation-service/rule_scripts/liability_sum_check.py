def process(*args):
    t,ltd,std,cl = args
    try:
        t=float(t); ltd=float(ltd); std=float(std); cl=float(cl)
    except Exception:
        return {'valid':False,'description':'All inputs must be numeric'}
    calc=ltd+std+cl
    if abs(t-calc)<1e-9:
        return {'valid':True,'description':'Liabilities sum is correct'}
    else:
        return {'valid':False,'description':f'Expected {calc}, got {t}'}