def process(*args):
    f,i,r,u,p,other=args
    total=sum(v for v in (f,i,r,u,p,other) if v is not None)
    return {'valid': abs(total-args[0])<1e-6 if args else True,'description':''}
