import math

def process(profit_before_tax, tax_charge, profit_after_tax):
    result = profit_before_tax - tax_charge
    valid = math.isclose(result, profit_after_tax, rel_tol=1e-6, abs_tol=1e-4)
    return {"valid": valid, "description": f"PBT({profit_before_tax}) - Tax({tax_charge}) = {result}, PAT={profit_after_tax}"}
