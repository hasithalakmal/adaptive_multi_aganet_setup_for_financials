def process(profit_before_tax, tax_charge, profit_after_tax):
    try:
        pbt = float(profit_before_tax)
        tc = float(tax_charge)
        pat = float(profit_after_tax)
        expected = pbt - tc
        valid = abs(expected - pat) < 0.01
        desc = f"PAT consistent: {pbt} - {tc} == {pat}" if valid else f"PAT mismatch: expected {expected}, got {pat}"
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric input"}
    return {"valid": valid, "description": desc}