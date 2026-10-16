def process(total_assets, total_liabilities, total_equity):
    try:
        ta, tl, te = float(total_assets), float(total_liabilities), float(total_equity)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Could not convert inputs to numeric values."}
    if ta == tl + te:
        return {"valid": True, "description": "Balance sheet equation holds: Total Assets = Total Liabilities + Total Equity."}
    return {"valid": False, "description": "Balance sheet equation violated: Total Assets != Total Liabilities + Total Equity."}