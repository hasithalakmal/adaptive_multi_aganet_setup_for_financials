def process(*args):
    short_term_debt, current_liabilities = args
    valid = short_term_debt <= current_liabilities
    return {"valid": valid, "description": "short_term_debt does not exceed current_liabilities"}