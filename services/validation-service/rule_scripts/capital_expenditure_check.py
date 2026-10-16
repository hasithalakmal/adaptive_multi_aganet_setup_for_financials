def process(*args):
    if len(args)!=3: return {'valid':False,'description':'wrong number of arguments'}
    capex, op_cf, inv_cf=args
    try:
        cap=float(capex); op=float(op_cf); inv=float(inv_cf)
    except Exception as e:
        return {'valid':False,'description':'non numeric values'}
    if cap<0:
        return {'valid':False,'description':'capex negative'}
    if cap>op+inv:
        return {'valid':False,'description':'capex exceeds cash flows'}
    return {'valid':True,'description':'pass'}