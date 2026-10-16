def process(*args):
    fiscalyearend, reportyear = args
    try:
        import datetime
        fy = datetime.datetime.strptime(fiscalyearend, '%Y-%m-%d')
        yr = int(reportyear)
        last = datetime.datetime(yr,12,31)
        if fy<=last:
            return {'valid':True,'description':'Fiscal year end is before or on December 31 of report year.'}
        else:
            return {'valid':False,'description':'Fiscal year end is after December 31 of report year.'}
    except Exception:
        return {'valid':False,'description':'Invalid date or year format.'}
