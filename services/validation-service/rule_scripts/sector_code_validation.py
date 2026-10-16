def process(*args):
    sector_code=args[0]
    valid_codes={'A','B','C','D','E'}
    if isinstance(sector_code,str) and sector_code in valid_codes:
        return {'valid':True,'description':'sector code is valid'}
    else:
        return {'valid':False,'description':'sector code is invalid'}