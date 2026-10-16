def process(long_term_borrowings,deferred_tax_liabilities,other_non_current_liabilities):
    try:
        s=float(long_term_borrowings)+float(deferred_tax_liabilities)+float(other_non_current_liabilities)
        return {'valid': True, 'description': ''}
    except Exception as e:
        return {'valid': False, 'description': str(e)}