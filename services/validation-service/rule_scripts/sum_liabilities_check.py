def process(*args):
    if len(args)!=4:
        return {'valid':False,'description':'Incorrect number of arguments'}
    try:
        tl, ltd, std, cl = args
        tl_f=float(tl); ltd_f=float(ltd); std_f=float(std); cl_f=float(cl)
        sum_val=ltd_f+std_f+cl_f
        if abs(tl_f-sum_val)<1e-9:
            return {'valid':True,'description':'total_liabilities matches sum'}
        else:
            return {'valid':False,'description':'total_liabilities does not match sum'}
    except Exception:
        return {'valid':False,'description':'Non-numeric input'}}