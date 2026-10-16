import math
def process(profit_before_tax, tax_charge, profit_after_tax):
    try:
        if all(x is None for x in (profit_before_tax, tax_charge, profit_after_tax)):
            return {"valid": True, "description": "All values are None"}
        if any(x is None for x in (profit_before_tax, tax_charge, profit_after_tax)):
            return {"valid": False, "description": "One or more values are None"}
        pbt, tax, pat = float(profit_before_tax), float(tax_charge), float(profit_after_tax)
        # Check equality with a tolerance
        expected = pbt - tax
        if math.isclose(pat, expected, abs_tol=0.01):
            return {"valid": True, "description": "profit_after_tax equals profit_before_tax - tax_charge"}
        else:
            return {"valid": False, "description": f"Mismatch: expected {expected}, got {pat}"}
    except (ValueError, TypeError) as e:
        return {"valid": False, "description": f"Invalid input types or formats: {e}"}