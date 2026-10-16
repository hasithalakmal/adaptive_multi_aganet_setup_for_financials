def process(pretax_income_usd_m, tax_expense_usd_m, net_income_usd_m):
    if pretax_income_usd_m is None or tax_expense_usd_m is None or net_income_usd_m is None:
        return {"valid": False, "description": "One or more inputs are missing (None)."}
    try:
        pretax = float(pretax_income_usd_m)
        tax = float(tax_expense_usd_m)
        net = float(net_income_usd_m)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Inputs are not numeric."}
    expected = pretax - tax
    tolerance = max(0.01, abs(expected) * 0.001)
    if abs(expected - net) <= tolerance:
        return {"valid": True, "description": "Net income equals pretax income minus tax expense within tolerance."}
    else:
        return {"valid": False, "description": f"Net income ({net:.4f}) does not equal pretax ({pretax:.4f}) minus tax ({tax:.4f}) = {expected:.4f} within tolerance."}