def process(profit_before_tax, tax_charge, profit_after_tax):
    if any([p is None for p in [profit_before_tax, tax_charge, profit_after_tax]]):
        return {"valid": False, "description": "Missing required values"}
    try:
        expected = float(profit_before_tax) - float(tax_charge)
        actual = float(profit_after_tax)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Numeric conversion failure"}
    if abs(expected - actual) < 1e-5:
        return {"valid": True, "description": "Profit after tax is consistent"}
    return {"valid": False, "description": "Profit after tax does not match expected"}