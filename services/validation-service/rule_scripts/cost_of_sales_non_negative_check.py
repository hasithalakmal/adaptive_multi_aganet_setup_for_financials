def process(*args):
    cost= args[0] if args else None
    valid=False
    desc='cost_of_sales must be a non-negative number'
    if isinstance(cost,(int,float)):
        if cost>=0:
            valid=True
            desc='valid'
    return {'valid':valid,'description':desc}