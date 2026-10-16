import re

def process(*args):
    period=args[0]
    m=re.match(r'^[0-9]{4}-(0[1-9]|1[0-2])$',period or '')
    if m:
        return {'valid':True,'description':'OK'}
    return {'valid':False,'description':'reporting_period must be YYYY-MM'}