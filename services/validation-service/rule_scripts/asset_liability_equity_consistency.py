def process(total_assets, total_liabilities, total_equity):
    try:
        ta = float(total_assets)
        tl = float(total_liabilities)
        te = float(total_equity)
        valid = abs(ta - (tl + te)) < 0.01  # Allow small float tolerance
        return {"valid": valid, "description": "Total assets equals total liabilities plus total equity" if valid else "Total assets does NOT equal total liabilities plus total equity"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid input values"}