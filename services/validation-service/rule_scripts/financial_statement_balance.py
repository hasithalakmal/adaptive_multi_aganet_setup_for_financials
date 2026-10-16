def process(*args):
    ta, tl, te = args
    try:
        ta=float(ta); tl=float(tl); te=float(te)
        valid=abs(ta-(tl+te))<0.01
    except Exception:
        return {'valid':False,'description':'Invalid numeric inputs'}
    return {'valid':valid,'description':'Total Assets equals Total Liabilities plus Total Equity' if valid else 'Mismatch between totals'}