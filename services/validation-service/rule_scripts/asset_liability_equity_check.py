def process(*args):
    if len(args)!=3:return {'valid':False,'description':'incorrect number of inputs'}
    a,l,s=args
    try:
        a=float(a);l=float(l);s=float(s)
    except Exception:
        return {'valid':False,'description':'non numeric values'}
    diff=abs((l+s)-a)
    if diff<=1e-6:
        return {'valid':True,'description':'balance sheet balances'}
    return {'valid':False,'description':'balance sheet mismatch, diff={:.6f}'.format(diff)}}