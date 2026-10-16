def process(*args):
    total_assets, shareholders_equity, total_liabilities = args
    if int(total_liabilities) == (int(total_assets) + int(shareholders_equity)):
        return {'valid': True, 'description': ''}
    else:
        return {'valid': False, 'description': 'Total assets and equity do not match total liabilities'}