import re
from datetime import datetime

def process(*args):
    reporting_period=args[0]
    pattern=r'^(\d{4})-(\d{2})-(\d{2})$'
    m=re.match(pattern,reporting_period)
    if not m:
        return{'valid':False,'description':'Incorrect format'}
    try:
        datetime.strptime(reporting_period,'%Y-%m-%d')
    except ValueError:
        return{'valid':False,'description':'Invalid date'}
    return{'valid':True,'description':'Valid'}