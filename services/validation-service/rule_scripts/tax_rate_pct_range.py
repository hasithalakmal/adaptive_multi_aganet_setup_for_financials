def process(*args):
    try:
        val=float(args[0])
    except Exception:
        return {'valid':False,'description':'tax_rate_pct must be numeric'}
    if 0<=val<=100:
        return {'valid':True,'description':'tax rate within range'}
    return {'valid':False,'description':'tax_rate_pct out of range 0-100'}