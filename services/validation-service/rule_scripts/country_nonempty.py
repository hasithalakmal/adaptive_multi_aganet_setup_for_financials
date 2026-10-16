def process(*args):
    country=args[0]
    if isinstance(country,str) and country.strip():
        return {'valid':True,'description':'Valid'}
    else:
        return {'valid':False,'description':'Country must not be empty'}