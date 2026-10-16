import re

def process(*args):
    reporting_period=args[0]
    pattern=r'^[0-9]{4}-[0-9]{2}-[0-9]{2}$'
    if isinstance(reporting_period,str) and re.match(pattern,reporting_period):
        return {"valid":True,"description":""}
    else:
        return {"valid":False,"description":"reporting_period must be in YYYY-MM-DD format"}
