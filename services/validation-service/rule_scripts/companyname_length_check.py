def process(*args):
    companyname=args[0]
    length=len(companyname) if isinstance(companyname,str) else 0
    valid=3<=length<=100
    desc='valid' if valid else 'Company name length must be between 3 and 100 characters'
    return {'valid':valid,'description':desc}