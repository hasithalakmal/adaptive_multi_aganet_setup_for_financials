def process(*args):
    investing_cf, capex = args
    try:
        inv=float(investing_cf)
        c=float(capex)
    except Exception:
        return {'valid':False,'description':'Inputs must be numeric'}
    if inv<=c:
        return {'valid':True,'description':'investing_cf is less than or equal to capex'}
    return {'valid':False,'description':'investing_cf exceeds capex'}