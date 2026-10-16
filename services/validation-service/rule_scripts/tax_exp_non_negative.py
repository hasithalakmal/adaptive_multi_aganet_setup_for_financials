def process(tax_expense_usd_m):
    try:
        value = float(tax_expense_usd_m)
        valid = value >= 0
    except (ValueError, TypeError):
        valid = False
        value = tax_expense_usd_m
    return {"valid": valid, "description": f"Tax expense is {'non-negative' if valid else 'negative or invalid'}"}}