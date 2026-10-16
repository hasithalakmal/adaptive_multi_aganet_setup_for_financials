import re

def process(*args):
    reporting_period=args[0]
    if not isinstance(reporting_period,str):
        return{"valid":False,"description":"reporting_period must be a string"}
    if not re.fullmatch(r"\d{4}",reporting_period):
        return{"valid":False,"description":"reporting_period must be 4 digits"}
    year=int(reporting_period)
    if 1900<=year<=2100:
        return{"valid":True,"description":""}
    return{"valid":False,"description":"year out of realistic range"}