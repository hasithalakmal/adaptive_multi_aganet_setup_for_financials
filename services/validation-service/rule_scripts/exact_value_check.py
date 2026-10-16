def process(*args):
    expected='snapshotdb_gcc_financial_data_2024'
    val=args[0] if args else None
    return {'valid': val==expected,'description': 'matches expected' if val==expected else 'does not match'}