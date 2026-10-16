def process(gross_earnings, selling_general_admin, profit_before_interest_tax):
    valid = (gross_earnings - selling_general_admin) == profit_before_interest_tax
    if valid:
        return {"valid": True, "description": "PBIT consistent"}
    else:
        return {"valid": False, "description": "PBIT inconsistent"}