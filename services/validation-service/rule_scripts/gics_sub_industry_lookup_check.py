def process(*args):
    sub = args[0] if args else None
    known = {'Software','Pharmaceuticals','Renewable Energy','Semiconductors','Retail','Banking'}
    valid = isinstance(sub,str) and sub.strip() in known
    return {'valid':valid,'description':('known' if valid else 'unknown or missing gics_sub_industry')}
