def process(profit_after_tax, basic_earnings_per_share):
    try:
        pat = float(profit_after_tax)
        eps = float(basic_earnings_per_share)
    except (TypeError, ValueError):
        return {'valid': False, 'description': 'Non-numeric input values'}
    if pat > 0 and eps <= 0:
        return {'valid': False, 'description': 'EPS must be positive when PAT is positive'}
    return {'valid': True, 'description': 'EPS consistency check passed'}