def process(*args):
    sector=args[0]
    if isinstance(sector,str) and sector.strip():
        return {'valid':True,'description':'Sector non-empty'}
    return {'valid':False,'description':'Sector must not be empty'}