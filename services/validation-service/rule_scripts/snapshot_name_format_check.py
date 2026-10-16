import re
def process(*args):
    # Expect a single snapshot name string
    if not args:
        return {"valid":False,"description":"No input provided"}
    name=args[0]
    # Pattern: snapshotdb_gcc_financial_data_YYYY where YYYY is 4 digits
    pattern=r'^snapshotdb_gcc_financial_data_\d{4}$'
    if isinstance(name,str) and re.match(pattern,name):
        return {"valid":True,"description":"Snapshot name matches required format"}
    return {"valid":False,"description":"Snapshot name must be 'snapshotdb_gcc_financial_data_YYYY' with a 4‑digit year"}