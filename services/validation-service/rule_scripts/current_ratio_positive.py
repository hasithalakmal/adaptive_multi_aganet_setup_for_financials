def process(current_assets, current_liabilities):
    if current_assets is None or current_liabilities is None:
        return {"valid": False, "description": "Missing data"}
    try:
        ca = float(current_assets)
        cl = float(current_liabilities)
        ratio = ca / cl if cl != 0 else float('inf')
        valid = ratio >= 0
        desc = f"Current Ratio {ratio:.2f}" if cl != 0 else "Div by zero"
        return {"valid": valid, "description": desc}
    except (ValueError, ZeroDivisionError):
        return {"valid": False, "description": "Invalid numeric input"}