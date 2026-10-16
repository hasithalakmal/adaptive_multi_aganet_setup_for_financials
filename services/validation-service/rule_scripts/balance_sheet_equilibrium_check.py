def process(*args):
    total_assets, total_liabilities, shareholders_equity = args
    valid = total_assets == total_liabilities + shareholders_equity
    desc = 'balance sheet is in equilibrium' if valid else 'balance sheet is not in equilibrium'
    return {'valid': valid, 'description': desc}
