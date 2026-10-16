def process(dividends_per_share, shares_outstanding_m):
    try:
        dps = float(dividends_per_share)
        shares = float(shares_outstanding_m)
        if dps < 0:
            return {'valid': False, 'description': 'Dividends per share must be non-negative'}
        if shares < 0:
            return {'valid': False, 'description': 'Shares outstanding must be non-negative'}
        total_dividends = dps * shares
        if total_dividends < 0:
            return {'valid': False, 'description': 'Total dividends must be non-negative'}
        return {'valid': True, 'description': 'Dividends per share and total dividends are valid'}
    except (ValueError, TypeError) as e:
        return {'valid': False, 'description': f'Invalid input values: {str(e)}'}