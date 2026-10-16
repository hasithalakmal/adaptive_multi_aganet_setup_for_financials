def process(pe_ratio):
    if pe_ratio is None:
        return {'valid':True,'description':'PE ratio not provided'}
    try:
        val=float(pe_ratio)
    except Exception:
        return {'valid':False,'description':'PE ratio is not a number'}
    if val>=0:
        return {'valid':True,'description':'PE ratio is non-negative'}
    return {'valid':False,'description':'PE ratio is negative'}