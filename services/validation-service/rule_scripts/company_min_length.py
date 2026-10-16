def process(*args):
    company=args[0]
    if isinstance(company,str) and len(company.strip())>=3:
        return {'valid':True,'description':''}
    return {'valid':False,'description':'company name too short'}