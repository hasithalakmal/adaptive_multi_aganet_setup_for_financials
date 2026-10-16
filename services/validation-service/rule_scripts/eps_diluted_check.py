def process(*args):
    net_income, shares, eps = args
    try:
        net=float(net_income); sh=float(shares); e=float(eps)
    except Exception:
        return {'valid':False,'description':'Inputs must be numeric'}
    if shares==0:
        return {'valid':False,'description':'Shares cannot be zero'}
    calc=net/sh
    if abs(calc-e)<=1e-6:
        return {'valid':True,'description':'eps_diluted is correct'}
    else:
        return {'valid':False,'description':'eps_diluted mismatch'}