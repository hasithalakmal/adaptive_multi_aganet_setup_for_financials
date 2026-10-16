import datetime

def process(*args):
    fiscal_year_end=args[0]
    try:
        if isinstance(fiscal_year_end,str):
            fy=date_from_str(fiscal_year_end)
        else:
            fy=fiscal_year_end
    except Exception:
        return {'valid':False,'description':'Invalid date format'}
    today=datetime.datetime.now().date()
    return {'valid':fy<=today,'description':''}

def date_from_str(s):
    for fmt in ('%Y-%m-%d','%d/%m/%Y','%m/%d/%Y'):
        try:
            return datetime.datetime.strptime(s,fmt).date()
        except ValueError:
            continue
    raise ValueError('unparseable date')