def process(*args):
    try:
        o,i=map(float,args)
    except Exception:
        return{'valid':False,'description':'Invalid numeric values'}
    if o>=i:
        return{'valid':True,'description':'operatingincome >= netincome'}
    return{'valid':False,'description':'operatingincome < netincome'}