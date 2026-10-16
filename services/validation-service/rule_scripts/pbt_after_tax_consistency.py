def process(profit_before_tax, tax_charge, profit_after_tax):
    try:
        pbt = float(profit_before_tax)
        t = float(tax_charge)
        pat = float(profit_after_tax)
        expected = pbt - t
        valid = abs(expected - pat) < 1e-6
        return {"valid": valid, "description": f"PBT({pbt:.2f}) - Tax({t:.2f}) = {expected:.2f} vs PAT({pat:.2f})"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Non-numeric input"}
