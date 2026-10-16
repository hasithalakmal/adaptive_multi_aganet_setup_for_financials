def process(*args):
    if len(args)!=4:return{'valid':False,'description':'wrong number of args'}
    net, op, inv, fin=args
    try:
        expected=sum(map(float,[op,inv,fin]))
    except Exception:
        return{'valid':False,'description':'invalid numeric values'}
    if abs(float(net)-expected)<1e-6:
        return{'valid':True,'description':'sum matches'}
    return{'valid':False,'description':'sum mismatch'}