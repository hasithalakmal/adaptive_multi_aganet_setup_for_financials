def process(*args):
    try:
        val=args[0]
        valid=bool(isinstance(val,(int,float)) and val>0)
        desc='positive' if valid else 'non‑positive or invalid type'
    except Exception:
        valid=False
        desc='error processing input'
    return {'valid':valid,'description':desc}