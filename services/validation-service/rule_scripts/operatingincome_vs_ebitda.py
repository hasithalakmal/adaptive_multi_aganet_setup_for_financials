def process(*args):
    if len(args)!=2:
        return {'valid':False,'description':'incorrect number of arguments'}
    operatingincome, ebitda=args
    try:
        op=float(operatingincome)
        eb=float(ebitda)
    except Exception:
        return {'valid':False,'description':'operatingincome and ebitda must be numeric'}
    if op>=eb:
        return {'valid':True,'description':'operating income >= EBITDA'}
    else:
        return {'valid':False,'description':'operating income < EBITDA'}