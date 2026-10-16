def process(*args):
    for v in args:
        try:
            if float(v)<0:
                return {'valid':False,'description':'Negative value found'}
        except Exception:
            return {'valid':False,'description':'Non numeric value'}
    return {'valid':True,'description':'All values non-negative'}