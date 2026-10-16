def process(*args):
    pe=args[0]
    if pe is None:
        return {'valid':True,'description':'pe_ratio is null'}
    try:
        val=float(pe)
    except Exception:
        return {'valid':False,'description':'pe_ratio is not numeric'}
    if val>0:
        return {'valid':True,'description':'pe_ratio positive'}
    return {'valid':False,'description':'pe_ratio not positive'}