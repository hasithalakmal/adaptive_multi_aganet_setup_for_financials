def process(total_non_current_assets, total_current_assets, total_assets):
    if total_non_current_assets is None or total_current_assets is None or total_assets is None:
        return {"valid": False, "description": "Missing required fields"}
    try:
        expected = float(total_non_current_assets) + float(total_current_assets)
        actual = float(total_assets)
        valid = abs(expected - actual) < 1e-6
        return {"valid": valid, "description": f"Expected {expected}, got {actual}"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Non-numeric input"}
