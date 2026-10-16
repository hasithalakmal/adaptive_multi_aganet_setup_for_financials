def process(*args):
    vals=args
    valid=all(-1<=v<=1 for v in vals)
    return {'valid':valid,'description':"All metrics within [-1,1]" if valid else"Some metrics out of range"}
