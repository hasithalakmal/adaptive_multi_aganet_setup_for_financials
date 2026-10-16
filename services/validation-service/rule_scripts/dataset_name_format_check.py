import re

def process(*args):
    name=args[0]
    pattern=r'^snapshotdb_[a-z]+_financial_data_\d{4}$'
    valid=bool(re.match(pattern,name))
    return {'valid':valid,'description':name if valid else 'Invalid format'}