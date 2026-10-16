def process(*args):
    operating_income, ebitda = args
    valid = ebitda >= operating_income
    return {"valid": valid, "description": "EBITDA >= Operating Income check"}