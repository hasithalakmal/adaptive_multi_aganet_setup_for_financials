import re
def process(*args):
    if not args:
        return {"valid":False,"description":"No input"}
    s=args[0]
    match=re.fullmatch(r'snapshotdb_gcc_financial_data_(\d{4})',s)
    if match:
        return {"valid":True,"description":"Match"}
    else:
        return {"valid":False,"description":"Invalid format"}
