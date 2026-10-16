def process(*args):
    if len(args)!=2:
        return {'valid':False,'description':'Expected opinc and netinc'}
    opinc,netinc=args
    try:
        opinc=float(opinc)
        netinc=float(netinc)
    except Exception:
        return {'valid':False,'description':'Inputs must be numeric'}
    if netinc>opinc:
        return {'valid':False,'description':'Net income exceeds operating income'}
    return {'valid':True,'description':'Net income within operating income'}