def process(*args):
    country=args[0]
    valid= isinstance(country,str) and len(country)==2 and country.isalpha()
    desc='country code must be 2 alphabetic characters' if not valid else ''
    return {'valid':valid,'description':desc}
