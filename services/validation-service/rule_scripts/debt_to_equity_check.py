def process(*args):
    try:
        liab, equity = args
        debt_to_equity = liab / equity if equity else float('inf')
        valid = 0 <= debt_to_equity < 5
        desc = f'Debt/Equity={debt_to_equity:.2f}, valid={valid}'
        return {'valid': valid, 'description': desc}
    except Exception as e:
        return {'valid': False, 'description': f'Error: {e}'}