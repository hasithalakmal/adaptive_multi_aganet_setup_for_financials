def process(total_non_current_assets, total_current_assets, total_assets) :
    try:
        a = float(total_non_current_assets)
        b = float(total_current_assets)
        c = float(total_assets)
        if abs((a + b) - c) <= 0.01:
            return {"valid": True, "description": "Sum of assets matches total_assets."}
        return {"valid": False, "description": f"Sum of non-current ({a}) and current ({b}) assets does not match total_assets ({c})."}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid or non-numeric input values."}