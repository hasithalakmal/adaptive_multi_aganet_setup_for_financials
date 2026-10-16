import datetime

def process(*args):
    fiscal_year=args[0]
    try:
        y=int(fiscal_year)
    except Exception:
        return {'valid':False,'description':'fiscal_year not integer'}
    now=datetime.datetime.now().year
    if 1900<=y<=now+5:
        return {'valid':True,'description':'fiscal_year within valid range'}
    return {'valid':False,'description':'fiscal_year out of range'}