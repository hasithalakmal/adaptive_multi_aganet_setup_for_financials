def process(*args):
    if len(args)!=2:return{'valid':False,'description':'Expected two numeric inputs'}
    try:
        d=float(args[0]);e=float(args[1])
    except Exception:
        return{'valid':False,'description':'Non-numeric input'}
    if d<=e:
        return{'valid':True,'description':'Dividends per Share <= EPS Basic'}
    return{'valid':False,'description':'Dividends per Share exceeds EPS Basic'}