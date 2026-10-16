def process(profit_before_tax, tax_charge, profit_after_tax):
    expected = profit_before_tax - tax_charge
    valid = abs(expected - profit_after_tax) < 0.01
    desc = "Reconciled successfully" if valid else f"Mismatch: expected {expected}, got {profit_after_tax}"
    return {"valid": valid, "description": desc}