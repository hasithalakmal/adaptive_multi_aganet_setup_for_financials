import re
def process(*args):
    val=args[0] if args else ''
    pat=r'^snapshotdb_gcc_financial_data_\d{4}$'
    if re.match(pat,val):
        return {"valid":True,"description":"Pattern matches"}
    return {"valid":False,"description":"Value does not match required pattern snapshotdb_gcc_financial_data_YYYY"}