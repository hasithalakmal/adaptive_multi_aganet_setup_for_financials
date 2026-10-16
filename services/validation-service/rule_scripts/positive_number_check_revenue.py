def process(*args):
    revenue = args[0]
    valid = isinstance(revenue,(int,float)) and revenue>0
    desc = '' if valid else 'Revenue must be positive'
    return {'valid':valid,'description':desc}