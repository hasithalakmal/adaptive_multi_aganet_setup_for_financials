def process(*args):
    allowed={'TECH','FIN','HEALTH','RETAIL','MANU','ENERGY'}
    val=args[0] if args else None
    if isinstance(val,str) and val.upper() in allowed:
        return {'valid':True,'description':'Industry classification is allowed.'}
    return {'valid':False,'description':'Invalid industry classification.'}
