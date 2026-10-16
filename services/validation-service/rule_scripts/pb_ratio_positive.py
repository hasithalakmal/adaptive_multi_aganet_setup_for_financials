def process(*args):
    pb_ratio=args[0]
    if isinstance(pb_ratio,(int,float)) and pb_ratio>0:
        return {'valid':True,'description':'pb_ratio is positive'}
    else:
        return {'valid':False,'description':'pb_ratio must be positive'}