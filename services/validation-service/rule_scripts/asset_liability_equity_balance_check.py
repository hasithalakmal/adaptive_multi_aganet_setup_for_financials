import math

def process(total_assets, total_liabilities, shareholders_equity, minority_interest):
    """Validate balance sheet equilibrium."""
    try:
        total_assets = float(total_assets)
        total_liabilities = float(total_liabilities)
        shareholders_equity = float(shareholders_equity)
        minority_interest = float(minority_interest)
        
        # Check if values are valid numbers
        if any(math.isnan(x) or math.isinf(x) for x in [total_assets, total_liabilities, shareholders_equity, minority_interest]):
            return {"valid": False, "description": "Input values must be finite numbers"}
        
        # Calculate the sum of liabilities and equity components
        liabilities_and_equity = total_liabilities + shareholders_equity + minority_interest
        
        # Use a small tolerance for floating-point comparison
        tolerance = 1e-6
        is_valid = math.isclose(total_assets, liabilities_and_equity, rel_tol=0, abs_tol=tolerance)
        
        description = (
            f"Balance sheet equilibrium {'satisfied' if is_valid else 'not satisfied'}: "
            f"Total Assets ({total_assets}) {'≈' if is_valid else '≠'} "
            f"Liabilities ({total_liabilities}) + Shareholders' Equity ({shareholders_equity}) + "
            f"Minority Interest ({minority_interest}) = {liabilities_and_equity}"
        )
        
        return {"valid": is_valid, "description": description}
    except (ValueError, TypeError) as e:
        return {"valid": False, "description": f"Invalid input types: {str(e)}"}
