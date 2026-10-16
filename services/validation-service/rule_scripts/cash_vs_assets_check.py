def process(*args):
    cash, assets = args
    try:
        c=float(cash); a=float(assets)
    except Exception:
        return {'valid':False,'description':'non numeric values'}
    if c<=a:
        return {'valid':True,'description':''}
    return {'valid':False,'description':'cash exceeds current assets'}