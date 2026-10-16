def process(*args):
    rev, exp = args
    if not (isinstance(rev,(int,float)) and isinstance(exp,(int,float))):
        return {'valid':False,'description':'Inputs must be numbers'}
    if exp<=rev:
        return {'valid':True,'description':'Operating expenses within revenue'}
    return {'valid':False,'description':'Operating expenses exceed revenue'}