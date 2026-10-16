def process(*args):
    if len(args)!=2:
        return {'valid':False,'description':'Invalid number of arguments'}
    exp, rev=map(float,args)
    if exp<0:
        return {'valid':False,'description':'Operating expenses must be non‑negative'}
    if exp>=rev:
        return {'valid':False,'description':'Operating expenses must be less than revenue'}
    return {'valid':True,'description':'Valid'}