def process(*args):
    try:
        tax_charge, profit = args
        valid = tax_charge <= profit
        desc = "ok" if valid else "tax_charge exceeds profit_before_tax"
    except Exception as e:
        valid = False
        desc = f"error: {e}"
    return {"valid": valid, "description": desc}