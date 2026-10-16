def process(*args):
    if len(args)<4:
        return {'valid':False,'description':'insufficient arguments'}
    a,b,c,total=args[:4]
    try:
        s=float(a)+float(b)+float(c)
        t=float(total)
    except Exception:
        return {'valid':False,'description':'non-numeric input'}
    if abs(s-t)<=1e-6:
        return {'valid':True,'description':'sum matches'}
    return {'valid':False,'description':'sum does not match total'}