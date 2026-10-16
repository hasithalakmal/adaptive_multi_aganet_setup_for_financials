def process(*args):
    dps=args[0]
    try:
        val=float(dps)
    except Exception:
        return{'valid':False,'description':'dividends_per_share must be numeric'}
    if val<0:
        return{'valid':False,'description':'dividends_per_share is negative'}
    return{'valid':True,'description':'dividends_per_share is non-negative'}