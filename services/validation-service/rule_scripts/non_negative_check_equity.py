def process(*args):
    total_equity=args[0]
    try:
        val=float(total_equity)
    except Exception:
        return {'valid':False,'description':'total_equity not numeric'}
    if val<0:
        return {'valid':False,'description':'total_equity negative'}
    return {'valid':True,'description':'total_equity non-negative'}