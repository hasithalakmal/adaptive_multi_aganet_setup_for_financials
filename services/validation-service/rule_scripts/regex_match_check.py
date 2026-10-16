import re

def process(*args):
    value=args[0] if args else ''
    pattern=r'^snapshotdb_gcc_financial_data_(\d{4})$'
    match=re.match(pattern,value)
    if match:
        year=int(match.group(1))
        if 2000<=year<=2099:
            return {"valid":True,"description":""}
    return {"valid":False,"description":"Invalid dataset name"}
