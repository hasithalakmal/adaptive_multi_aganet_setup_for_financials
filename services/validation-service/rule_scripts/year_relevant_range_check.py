def process(*args):
    year=args[0]
    try:
        y=int(year)
    except Exception:
        return {'valid':False,'description':'Year is not an integer'}
    from datetime import datetime
    cur=datetime.now().year
    if 1900<=y<=cur:
        return {'valid':True,'description':'Year is within range'}
    return {'valid':False,'description':'Year out of range'}