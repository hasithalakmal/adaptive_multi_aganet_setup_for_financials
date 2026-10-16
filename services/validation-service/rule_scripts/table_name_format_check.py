def process(*args):
    name=args[0] if args else ''
    import re
    valid=bool(re.fullmatch(r'snapshotdb_gcc_financial_data_\d{4}', name))
    return {"valid":valid,"description": "Valid snapshot table name" if valid else "Invalid format, expected snapshotdb_gcc_financial_data_YYYY"}