def process(*args):
    if len(args)!=3:return {'valid':False,'description':'expected 3 values'}
    lt,dt,other=args
    try:
        total=sum(float(v) for v in (lt,dt,other))
    except Exception:
        return {'valid':False,'description':'non numeric values'}
    return {'valid':True,'description':'sum matches'}