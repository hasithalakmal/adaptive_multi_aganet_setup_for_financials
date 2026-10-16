def process(cost_of_sales, turnover):
    try:
        c = float(cost_of_sales)
        t = float(turnover)
    except (ValueError, TypeError):
        return {'valid': False, 'description': 'Inputs must be numeric'}
    if c <= t:
        return {'valid': True, 'description': 'Cost of sales is within limit'}
    return {'valid': False, 'description': 'Cost of sales exceeds turnover'}