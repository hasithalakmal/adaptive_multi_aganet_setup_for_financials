def process(*args):
    tax, pretax = args
    try:
        if pretax == 0:
            valid = tax == 0
        else:
            ratio = tax/pretax
            valid = 0 <= ratio <= 1
        desc = "tax_expense_usd_m is within 0-100% of pretax_income_usd_m" if valid else "tax_expense_usd_m out of range"
    except Exception as e:
        valid = False
        desc = f"error: {e}"
    return {"valid": valid, "description": desc}