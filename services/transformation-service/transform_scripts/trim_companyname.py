def process(*args):
    companyname=args[0] if args else ''
    return {'outputs':{'companyname':companyname.strip()}}