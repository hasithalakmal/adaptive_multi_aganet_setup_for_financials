def process(*args):
    sectors={'Energy','Materials','Industrials','Consumer Discretionary','Consumer Staples'}
    sub_inds={'Oil & Gas Exploration','Steel','Aerospace','Apparel','Food Products'}
    if len(args)!=2:
        return {'valid':False,'description':'Expected 2 arguments'}
    gics_sector,gics_sub=args
    if not isinstance(gics_sector,str) or not isinstance(gics_sub,str):
        return {'valid':False,'description':'Both inputs must be strings'}
    if gics_sector not in sectors:
        return {'valid':False,'description':f'Sector {gics_sector!r} not recognized'}
    if gics_sub not in sub_inds:
        return {'valid':False,'description':f'Sub‑industry {gics_sub!r} not recognized'}
    return {'valid':True,'description':'GICS sector and sub‑industry are valid'}