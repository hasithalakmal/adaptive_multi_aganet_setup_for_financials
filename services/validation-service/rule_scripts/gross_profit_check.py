def process(*args):
    try:
        turnover, cost_of_sales = args
        gross = turnover - cost_of_sales
        return {'valid': True, 'description': f'gross_earnings={gross}'}
    except Exception as e:
        return {'valid': False, 'description': str(e)}