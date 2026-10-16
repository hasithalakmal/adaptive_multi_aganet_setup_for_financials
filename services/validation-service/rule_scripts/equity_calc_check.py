def process(total_assets, total_liabilities, total_equity):
    try:
        assets = float(total_assets)
        liabilities = float(total_liabilities)
        equity = float(total_equity)
        match = abs(assets - (liabilities + equity)) < 0.01
        return {"valid": match, "description": "Accounting equation: Total Assets = Total Liabilities + Total Equity"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric values"}