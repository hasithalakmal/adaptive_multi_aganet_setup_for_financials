def process(short_term_borrowings, trade_payables, other_current_liabilities, total_current_liabilities):
    try:
        components = [float(short_term_borrowings), float(trade_payables), float(other_current_liabilities)]
        expected = sum(components)
        valid = abs(expected - float(total_current_liabilities)) < 1e-6
        return {'valid': valid, 'description': ''}
    except Exception as e:
        return {'valid': False, 'description': str(e)}