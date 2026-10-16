from datetime import datetime

def process(*args):
    if len(args)!=1:
        return {'valid':False,'description':'Expected one argument'}
    year=args[0]
    try:
        y=int(year)
    except Exception:
        return {'valid':False,'description':'Year is not an integer'}
    current=datetime.now().year
    if 1900<=y<=current:
        return {'valid':True,'description':''}
    return {'valid':False,'description':f'Year {y} not in 1900-{current}'}