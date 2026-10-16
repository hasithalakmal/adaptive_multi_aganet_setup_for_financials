def process(*args):
    sector = args[0] if args else ''
    approved = {'Technology','Finance','Healthcare','Education','Retail'}
    if not isinstance(sector,str):
        return {'valid':False,'description':'sector must be a string'}
    if sector.strip() in approved:
        return {'valid':True,'description':'sector is approved'}
    return {'valid':False,'description':'sector not in approved list'}