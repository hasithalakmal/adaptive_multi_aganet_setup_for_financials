def process(*args):
    if len(args)<2:return{'valid':False,'description':'missing arguments'}
    basic, diluted=args[0],args[1]
    try:
        b=float(basic); d=float(diluted)
    except Exception:
        return{'valid':False,'description':'non-numeric values'}
    if d>=b:
        return{'valid':True,'description':'Diluted shares >= Basic shares'}
    return{'valid':False,'description':'Diluted shares < Basic shares'}}