def process(*args):
    profit_before_interest_tax, finance_costs = args
    valid = profit_before_interest_tax >= finance_costs
    description = "profit_before_interest_tax must be >= finance_costs" if not valid else ""
    return {"valid": valid, "description": description}
