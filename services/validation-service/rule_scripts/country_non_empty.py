def process(*args):
    country=args[0] if args else None
    if country and country.strip():
        return {'valid':True,'description':'Country is present'}
    else:
        return {'valid':False,'description':'Country must not be empty'}