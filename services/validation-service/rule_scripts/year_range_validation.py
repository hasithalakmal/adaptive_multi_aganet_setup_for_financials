import datetime

def process(*args):
    if len(args)!=1:
        return {'valid':False,'description':'Expected one argument'}
    year=args[0]
    try:
        y=int(year)
    except Exception:
        return {'valid':False,'description':'Year must be an integer'}
    current=datetime.datetime.now().year
    if 2000<=y<=current:
        return {'valid':True,'description':'Year within range'}
    return {'valid':False,'description':f'Year {y} outside 2000-{current}'}