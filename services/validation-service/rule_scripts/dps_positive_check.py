def process(*args):
    dps=args[0]
    try:
        val=float(dps)
    except Exception:
        return {'valid':False,'description':'dps not a number'}
    if val>0:
        return {'valid':True,'description':'dps is positive'}
    return {'valid':False,'description':'dps is not positive'}