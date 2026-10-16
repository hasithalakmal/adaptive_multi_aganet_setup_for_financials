def process(*args):
    payout = args[0]
    if not isinstance(payout, (int, float)) or isinstance(payout, bool):
        return {'valid': False, 'description': 'payout must be a number'}
    # Accept 0-100 (percent) or 0-1 (decimal)
    if payout < 0:
        return {'valid': False, 'description': 'payout ratio must be non-negative'}
    if payout > 100:
        return {'valid': False, 'description': 'payout ratio must not exceed 100'}
    return {'valid': True, 'description': 'payout ratio is within valid range [0, 100]'}