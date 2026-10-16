def process(profit_before_tax, tax_charge, profit_after_tax):
    try:
        pbt = float(profit_before_tax)
        tax = float(tax_charge)
        pat = float(profit_after_tax)
        expected = pbt - tax
        valid = abs(expected - pat) < 0.01
        return {"valid": valid, "description": "Profit after tax matches calculated value" if valid else f"Mismatch: expected {expected}, got {pat}"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric format"}