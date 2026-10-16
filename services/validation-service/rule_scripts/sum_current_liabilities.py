def process(*args):
    if len(args)<4:
        return {'valid':False,'description':'Insufficient arguments'}
    st, tp, oc, tot = args[:4]
    try:
        s = float(st)+float(tp)+float(oc)
        if abs(s-tot)<1e-6:
            return {'valid':True,'description':'Sum matches'}
        else:
            return {'valid':False,'description':f'Sum {s} does not equal total {tot}'}
    except Exception as e:
        return {'valid':False,'description':f'Invalid numeric values: {e}'}