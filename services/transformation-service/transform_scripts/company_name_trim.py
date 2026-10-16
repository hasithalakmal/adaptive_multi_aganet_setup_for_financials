def process(*args):
    company_full_name=args[0]
    return {'outputs':{'company_full_name':company_full_name.strip()}}
