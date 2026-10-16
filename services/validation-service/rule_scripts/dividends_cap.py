def process(dividends_per_share, eps_basic):
    try:
        dps = float(dividends_per_share)
        eps = float(eps_basic)
    except (ValueError, TypeError):
        return {'valid': False, 'description': 'Non-numeric input'}
    if eps < 0:
        if dps < 0:
            return {'valid': True, 'description': 'Both EPS and DPS are negative'}
        return {'valid': False, 'description': 'DPS positive, EPS negative'}
    if dps < 0:
        return {'valid': False, 'description': 'Negative dividends per share'}
    if eps == 0:
        valid = dps == 0
        return {'valid': valid, 'description': 'Zero EPS with non-zero DPS' if not valid else 'EPS and DPS are both zero'}
    ratio = dps / eps
    if ratio > 2.0:
        return {'valid': False, 'description': 'DPS more than 2x EPS_basic (high payout ratio)'}
    return {'valid': True, 'description': 'DPS is within 2x EPS_basic'}