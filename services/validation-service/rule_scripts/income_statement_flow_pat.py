def process(profit_before_tax, tax_charge, profit_after_tax):
    try:
        expected = profit_before_tax - tax_charge
        if abs(expected - profit_after_tax) < 0.01:
            return {"valid": True, "description": "Profit After Tax is consistent with the flow from Profit Before Tax and Tax Charge."}
        return {"valid": False, "description": f"Mismatch: Profit After Tax ({profit_after_tax}) does not equal Profit Before Tax ({profit_before_tax}) minus Tax Charge ({tax_charge}). Expected {expected}.",}
    except Exception as e:
        return {"valid": False, "description": f"Validation error: {str(e)}"}