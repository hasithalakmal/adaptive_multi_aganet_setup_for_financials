def process(*args):
    headcount=args[0]
    try:
        val=int(headcount)
        valid=val>0
    except Exception:
        valid=False
    description='headcount is a positive integer' if valid else 'headcount must be a positive integer'
    return {'valid':valid,'description':description}
