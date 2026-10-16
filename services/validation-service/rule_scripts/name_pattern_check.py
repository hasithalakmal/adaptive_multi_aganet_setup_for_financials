import re

def process(*args):
    value=args[0] if args else ''
    pattern=re.compile(r'^snapshotdb_gcc_financial_data_\d{4}$')
    valid=bool(pattern.fullmatch(value))
    desc='Matches pattern' if valid else 'Does not match pattern'
    return {'valid':valid,'description':desc}
