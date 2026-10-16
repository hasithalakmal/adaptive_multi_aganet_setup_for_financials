def process(*args):
    cost=args[0]
    valid=cost>=0
    desc='cost_of_sales must be non-negative' if not valid else 'valid'
    return {'valid':valid,'description':desc}