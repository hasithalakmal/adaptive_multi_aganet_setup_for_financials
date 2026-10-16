def process(*args):
    try:
        val=args[0]
    except Exception:
        return{'valid':False,'description':'missing employees value'}
    if isinstance(val,int) and val>=0:
        return{'valid':True,'description':'valid'}
    return{'valid':False,'description':'employees count must be non-negative'}