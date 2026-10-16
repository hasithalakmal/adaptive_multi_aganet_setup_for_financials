def process(*args):
    if len(args)!=5:
        return {'valid':False,'description':'Incorrect number of arguments'}
    inv, tr, oth, cash, total = args
    try:
        vals=[float(inv),float(tr),float(oth),float(cash),float(total)]
    except Exception:
        return {'valid':False,'description':'Non-numeric input'}
    expected=sum(vals[:4])
    if abs(expected-vals[4])<1e-6:
        return {'valid':True,'description':'Sum matches total'}
    return {'valid':False,'description':'Sum mismatch: expected %.2f, got %.2f'%(expected,vals[4])}