def process(*args):
    om=args[0]
    try:
        val=float(om)
    except Exception:
        return {'valid':False,'description':'Operating margin is not numeric'}
    if 0<=val<=100:
        return {'valid':True,'description':''}
    return {'valid':False,'description':'Operating margin out of range'}