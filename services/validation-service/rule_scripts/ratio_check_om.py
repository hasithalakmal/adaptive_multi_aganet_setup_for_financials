def process(*args):
    if len(args)!=2:
        return {'valid':False,'description':'expected 2 arguments'}
    opinc, rev = args
    try:
        opinc = float(opinc); rev = float(rev)
    except Exception:
        return {'valid':False,'description':'non-numeric input'}
    if rev==0:
        return {'valid':False,'description':'rev is zero'}
    om = opinc/rev
    return {'valid':True,'description':f'om={om}'}