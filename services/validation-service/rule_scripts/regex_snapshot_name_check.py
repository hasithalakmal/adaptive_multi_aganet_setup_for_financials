import re

def process(*args):
    name=args[0] if args else ''
    pattern=r'^snapshotdb_gcc_financial_data_\d{4}$'
    valid=bool(re.match(pattern,name))
    description='matches pattern' if valid else 'does not match pattern'
    return {'valid':valid,'description':description}
