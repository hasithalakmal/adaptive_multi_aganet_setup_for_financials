def process(*args):
    company=args[0]
    valid=1<=len(company)<=200
    desc='OK' if valid else 'Company name length must be between 1 and 200 characters'
    return {'valid':valid,'description':desc}
