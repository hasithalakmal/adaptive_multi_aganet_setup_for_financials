import datetime

def process(*args):
    fiscal_year_end=args[0]
    try:
        fy=datetime.datetime.strptime(fiscal_year_end,'%Y-%m-%d').date()
    except:
        return {'valid':False,'description':'invalid date format'}
    today=datetime.date.today()
    if fy>today:
        return {'valid':False,'description':'fiscal year end cannot be in the future'}
    return {'valid':True,'description':''}