def process(*args):
    total_assets, total_liabilities, total_equity = args
    if total_assets == total_liabilities + total_equity:
        return {'valid': True, 'description': 'Balance sheet equilibrium holds.'}
    else:
        return {'valid': False, 'description': f'Balance sheet mismatch: assets={total_assets} vs liabilities+equity={total_liabilities+total_equity}.'}