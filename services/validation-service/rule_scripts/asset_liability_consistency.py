def process(*args):
    total_assets, total_liabilities, shareholders_equity = args
    valid = abs(total_assets - (total_liabilities + shareholders_equity)) < 1e-6
    description = 'Assets match liabilities and equity' if valid else 'Mismatch: assets != liabilities + equity'
    return {'valid': valid, 'description': description}