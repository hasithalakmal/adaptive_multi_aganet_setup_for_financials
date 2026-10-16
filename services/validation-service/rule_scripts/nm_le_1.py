def process(*args):
    nm=args[0]
    try:
        val=float(nm)
        return {'valid':0<=val<=1,'description':''}
    except Exception:
        return {'valid':False,'description':'invalid numeric value'}