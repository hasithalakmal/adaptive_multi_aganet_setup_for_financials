def process(*args):
    """
    Validates that total_assets_usd_m equals total_liabilities_usd_m plus total_equity_usd_m.
    
    Args:
        *args: total_assets_usd_m, total_liabilities_usd_m, total_equity_usd_m
        
    Returns:
        dict: {"valid": bool, "description": str}
    """
    # Extract arguments with defaults for safety
    total_assets = args[0] if len(args) > 0 else 0
    total_liabilities = args[1] if len(args) > 1 else 0
    total_equity = args[2] if len(args) > 2 else 0
    
    # Tolerance for monetary comparisons (in millions)
    tolerance = 0.1
    
    # Calculate expected total from liabilities and equity
    expected_total = total_liabilities + total_equity
    
    # Check if assets match the sum within tolerance
    valid = abs(total_assets - expected_total) <= tolerance
    
    # Provide descriptive message
    if valid:
        description = f"Total assets ({total_assets:.2f}) equals liabilities ({total_liabilities:.2f}) plus equity ({total_equity:.2f}) within tolerance"
    else:
        diff = abs(total_assets - expected_total)
        description = f"Validation failed: total assets ({total_assets:.2f}) does not equal liabilities ({total_liabilities:.2f}) plus equity ({total_equity:.2f}). Difference: {diff:.2f} (tolerance: {tolerance:.2f})"
    
    return {"valid": valid, "description": description}