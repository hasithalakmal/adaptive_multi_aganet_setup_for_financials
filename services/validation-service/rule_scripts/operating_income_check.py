def process(*args):
    if len(args)!=4:return{'valid':False,'description':'wrong number of arguments'}
    gp,sga,rd,op=args
    try:
        exp=gp-sga-rd
        if abs(exp-op)<=1e-6:
            return{'valid':True,'description':'operating income matches formula'}
        return{'valid':False,'description':'operating income does not match formula'}
    except Exception as e:
        return{'valid':False,'description':str(e)}