def process(*args):
    try:
        nm=args[0]
        valid=isinstance(nm,(int,float)) and 0<=nm<=1
        desc='net margin within [0,1]' if valid else 'net margin out of range'
    except Exception:
        valid=False
        desc='invalid input'
    return {'valid':valid,'description':desc}