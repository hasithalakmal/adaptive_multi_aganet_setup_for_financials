def process(total_assets, total_liabilities, shareholders_equity, minority_interest):
    try:
        if any(x is None for x in [total_assets, total_liabilities, shareholders_equity, minority_interest]):
            return {"valid": False, "description": "Missing input values"}
        
        # Convert to float for consistent calculation
        assets = float(total_assets)
        liabilities = float(total_liabilities)
        equity = float(shareholders_equity)
        interest = float(minority_interest)
        
        # Calculate the right side of the accounting equation
        calculated_total = liabilities + equity + interest
        
        # Check if the sum matches total assets
        # Use a small tolerance to account for floating point errors
        tolerance = 0.01
        is_valid = abs(assets - calculated_total) <= tolerance
        
        if is_valid:
            description = "Accounting equation satisfied"
        else:
            description = f"Accounting equation failed: {assets} != {calculated_total}"
        
        return {"valid": is_valid, "description": description}
    except Exception as e:
        return {"valid": False, "description": f"Error processing inputs: {str(e)}"}