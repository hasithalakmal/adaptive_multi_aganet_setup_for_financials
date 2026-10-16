def process(*args):
    pe_ratio=args[0]
    if pe_ratio is None:
        return {'valid':True,'description':'pe_ratio is null, rule passes'}
    try:
        val=float(pe_ratio)
        if val>0:
            return {'valid':True,'description':'pe_ratio is positive'}
        else:
            return {'valid':False,'description':'pe_ratio must be greater than 0'}
    except Exception:
        return {'valid':False,'description':'pe_ratio is not a number'}