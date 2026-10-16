def process(*args):
    try:
        grossp=float(args[0])
        opinc=float(args[1])
    except Exception:
        return {'valid':False,'description':'non-numeric input'}
    if opinc>grossp:
        return {'valid':False,'description':'opinc exceeds grossp'}
    return {'valid':True,'description':'ok'}