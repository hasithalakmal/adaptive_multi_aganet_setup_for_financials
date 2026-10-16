def process(*args):
    try:
        ev=args[0]
        valid= isinstance(ev,(int,float)) and ev>0
        desc='EV/EBITDA is positive' if valid else 'EV/EBITDA must be a positive number'
    except Exception:
        valid=False
        desc='Invalid input for EV/EBITDA'
    return {'valid':valid,'description':desc}