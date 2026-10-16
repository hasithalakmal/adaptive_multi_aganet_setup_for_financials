def process(*args):
    period=args[0] if args else ''
    valid=False
    desc=''
    if isinstance(period,str) and len(period)==7 and period[4]=='-':
        year,month=period.split('-')
        if year.isdigit() and month.isdigit() and 1<=int(month)<=12:
            valid=True
    if not valid:
        desc='Period must be YYYY-MM with month 01-12'
    return {'valid':valid,'description':desc}