def process(*args):
    try:
        gm=args[0]
        valid=isinstance(gm,(int,float)) and 0<=gm<=100
        desc='Valid' if valid else 'Gross margin must be between 0 and 100 percent'
    except Exception:
        valid=False
        desc='Invalid input'
    return {'valid':valid,'description':desc}