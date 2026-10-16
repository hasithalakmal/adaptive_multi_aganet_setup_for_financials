def process(*args):
    try:
        total_assets, total_liabilities, shareholders_equity = args
        total_assets = float(total_assets)
        total_liabilities = float(total_liabilities)
        shareholders_equity = float(shareholders_equity)
    except Exception:
        return {"valid": False, "description": "Invalid or missing numeric inputs"}
    diff = total_assets - (total_liabilities + shareholders_equity)
    tolerance = 0.005 * total_assets  # 0.5% tolerance
    if abs(diff) <= tolerance:
        return {"valid": True, "description": "Balance within tolerance"}
    return {"valid": False, "description": f"Difference {diff:.2f} exceeds tolerance {tolerance:.2f}"}