import math

def process(marketcap, sales, ps_ratio):
    """Validate that PS ratio is approximately equal to Market Cap / Sales."""
    if None in (marketcap, sales, ps_ratio):
        return {"valid": False, "description": "Missing required values"}
    if sales == 0:
        return {"valid": False, "description": "Sales is zero, cannot compute PS ratio"}
    
    # Calculate expected PS ratio
    try:
        expected_ratio = marketcap / sales
    except (ZeroDivisionError, TypeError, ValueError) as e:
        return {"valid": False, "description": f"Cannot compute PS ratio: {str(e)}"}
    
    # Check if ratios are approximately equal
    try:
        # Use relative tolerance for better accuracy across scales
        tolerance = max(0.1, abs(expected_ratio) * 0.05)  # 5% tolerance or minimum 0.1
        is_valid = abs(ps_ratio - expected_ratio) <= tolerance
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid numerical values"}
    
    if is_valid:
        return {"valid": True, "description": f"PS ratio {ps_ratio:.2f} is consistent with Market Cap/Sales = {expected_ratio:.2f}"}
    else:
        return {"valid": False, "description": f"PS ratio {ps_ratio:.2f} is inconsistent with expected Market Cap/Sales = {expected_ratio:.2f}"}