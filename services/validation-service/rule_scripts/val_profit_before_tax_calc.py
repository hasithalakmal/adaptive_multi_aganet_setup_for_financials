def process(*args):
    pbi, fc, pbt = args
    expected = pbi - fc
    
    if all(v is None for v in (pbi, fc, pbt)):
        return {"valid": True, "description": "All fields are None."}
    
    if pbi is None or fc is None:
        return {"valid": False, "description": "profit_before_interest_tax and finance_costs are required."}
    
    if pbt is None:
        return {"valid": False, "description": "profit_before_tax is missing."}
    
    if abs(pbt - expected) < 1e-9:
        return {"valid": True, "description": "profit_before_tax calculation is correct."}
    
    return {"valid": False, "description": f"profit_before_tax ({pbt}) != profit_before_interest_tax ({pbi}) - finance_costs ({fc}) = {expected}"}
