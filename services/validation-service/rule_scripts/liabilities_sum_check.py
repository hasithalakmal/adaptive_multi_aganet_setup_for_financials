def process(*args):
    if len(args)!=4:
        return {'valid':False,'description':'Incorrect number of arguments'}
    total, lt, st, cur=args
    try:
        t=float(total); l=float(lt); s=float(st); c=float(cur)
    except Exception:
        return {'valid':False,'description':'All inputs must be numeric'}
    if abs(t-(l+s+c))<1e-6:
        return {'valid':True,'description':'Sum matches'}
    else:
        return {'valid':False,'description':'Sum mismatch'}