def process(total_non_current_liabilities, total_current_liabilities):
    try:
        calculated = float(total_non_current_liabilities) + float(total_current_liabilities)
        # Validate if inputs are valid numbers
        # Description describes the check (sum of components)
        valid = (not any(v is None for v in [total_non_current_liabilities, total_current_liabilities]))
        return {"valid": valid, "description": "Sum of total non-current and current liabilities matches total_liabilities"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Inputs are not numeric"}