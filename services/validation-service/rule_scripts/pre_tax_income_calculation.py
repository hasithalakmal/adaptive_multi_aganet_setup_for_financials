def process(operating_income_m_usd, interest_expense_m_usd, pretax_income_m_usd):
    try:
        expected = operating_income_m_usd - interest_expense_m_usd
        return {'valid': abs(expected - pretax_income_m_usd) < 1e-6, 'description': 'Pre-tax Income = Operating Income - Interest Expense'}
    except (TypeError, ValueError):
        return {'valid': False, 'description': 'Missing or invalid input'}