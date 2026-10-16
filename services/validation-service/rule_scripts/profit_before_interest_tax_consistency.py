def process(*args):
    gross, admin = args
    expected = gross - admin
    return {'valid': True, 'description': f'profit_before_interest_tax should be {expected}'}