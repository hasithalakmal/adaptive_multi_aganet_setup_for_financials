def process(*args):
    if len(args)!=2:return{'valid':False,'description':'Incorrect number of arguments'}
    ebitda, opinc=args
    try:
        e=float(ebitda); o=float(opinc)
    except Exception:
        return{'valid':False,'description':'Non-numeric values'}
    if e>o:
        return{'valid':False,'description':'EBITDA exceeds operating income'}
    return{'valid':True,'description':'Valid'}