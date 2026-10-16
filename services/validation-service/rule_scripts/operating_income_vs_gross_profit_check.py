def process(*args):
    if len(args)!=2:
        return {'valid':False,'description':'Expected 2 arguments'}
    op, gp = args
    try:
        op_f, gp_f = float(op), float(gp)
    except Exception:
        return {'valid':False,'description':'Non-numeric input'}
    if op_f>gp_f:
        return {'valid':False,'description':'Operating income exceeds gross profit'}
    return {'valid':True,'description':'Operating income is within gross profit'}