def process(*args):
    try:
        pct = float(args[0])
    except Exception:
        return {'valid':False,'description':'grossmarginpct must be a number'}
    if 0 <= pct <= 100:
        return {'valid':True,'description':'Gross margin percentage within range'}
    return {'valid':False,'description':'grossmarginpct outside 0-100'}