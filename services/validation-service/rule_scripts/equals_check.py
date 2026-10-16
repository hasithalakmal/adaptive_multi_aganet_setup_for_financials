def process(*args):
    expected='snapshotdb_gcc_financial_data_2022'
    val=args[0] if args else None
    is_valid=val==expected
    desc='Valid' if is_valid else 'Invalid'
    return {'valid':is_valid,'description':desc}
