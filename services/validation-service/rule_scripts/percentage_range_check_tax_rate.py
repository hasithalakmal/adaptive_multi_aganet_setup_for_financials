def process(*args):
    tax_rate=args[0]
    try:
        val=float(tax_rate)
    except Exception:
        return {'valid':False,'description':'tax_rate_pct must be a number'}
    if 0<=val<=100:
        return {'valid':True,'description':''}
    return {'valid':False,'description':'tax_rate_pct out of range 0-100'}