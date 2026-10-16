def process(total_debt_usd_m):
    valid = total_debt_usd_m >= 0
    return {"valid": valid, "description": f"Total debt {total_debt_usd_m} {'is' if valid else 'is not'} non-negative"}