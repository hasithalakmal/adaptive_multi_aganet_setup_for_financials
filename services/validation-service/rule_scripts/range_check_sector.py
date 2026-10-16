def process(*args):
    sector_code=args[0]
    try:
        code=int(sector_code)
    except Exception:
        return {'valid':False,'description':'not an integer'}
    if 100<=code<=199:
        return {'valid':True,'description':'valid'}
    else:
        return {'valid':False,'description':'out of range'}