def process(*args):
    try:
        roe=args[0]
        valid=isinstance(roe,(int,float)) and 0<=roe<=100
        desc='ROE within 0-100%' if valid else 'ROE out of range'
    except Exception as e:
        valid=False
        desc=str(e)
    return {'valid':valid,'description':desc}