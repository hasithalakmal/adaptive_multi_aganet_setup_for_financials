def process(reporting_period):
    import re
    if isinstance(reporting_period, int):
        year=reporting_period
        return {'valid':2000<=year<=2100,'description':''}
    if not isinstance(reporting_period,str):
        return {'valid':False,'description':'not a string'}
    # YYYY
    if re.fullmatch(r'\d{4}',reporting_period):
        year=int(reporting_period)
        return {'valid':2000<=year<=2100,'description':''}
    # YYYY-Q[1-4]
    m=re.fullmatch(r'(\d{4})-Q([1-4])',reporting_period)
    if m:
        year=int(m.group(1))
        return {'valid':2000<=year<=2100,'description':''}
    # YYYY-MM
    m=re.fullmatch(r'(\d{4})-(0[1-9]|1[0-2])',reporting_period)
    if m:
        year=int(m.group(1))
        return {'valid':2000<=year<=2100,'description':''}
    return {'valid':False,'description':'format not recognized'}