def process(*args):
    if len(args)!=1:
        return {'valid':False,'description':'wrong number of arguments'}
    val=args[0]
    try:
        v=float(val)
    except Exception:
        return {'valid':False,'description':'not a number'}
    if 0<=v<=100:
        return {'valid':True,'description':''}
    return {'valid':False,'description':'grossmarginpct out of range'}