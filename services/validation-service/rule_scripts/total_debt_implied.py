def process(total_debt_usd_m, total_liabilities_usd_m, total_equity_usd_m):
    valid = True
    desc = "Validation passed."
    
    # Check for valid numeric types
    if not all(isinstance(x, (int, float)) for x in [total_debt_usd_m, total_liabilities_usd_m, total_equity_usd_m]):
        valid = False
        desc = "All fields must be numeric."
    
    # Ensure total debt is non-negative
    elif total_debt_usd_m < 0:
        valid = False
        desc = "Total debt cannot be negative."
    
    # Ensure debt is logically consistent (debt should not exceed total liabilities)
    elif total_debt_usd_m > total_liabilities_usd_m + 1e-6:
        valid = False
        desc = "Total debt cannot exceed total liabilities."
    
    # Basic check: total liabilities + equity should be positive if both are present
    if valid and total_liabilities_usd_m + total_equity_usd_m < 0:
        valid = False
        desc = "Total liabilities plus equity should not be negative."
    
    return {"valid": valid, "description": desc}