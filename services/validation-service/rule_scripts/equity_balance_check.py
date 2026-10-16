def process(total_assets_m_usd, total_liabilities_m_usd):
    try:
        assets = float(total_assets_m_usd)
        liabilities = float(total_liabilities_m_usd)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Input values are not valid numbers."}
    
    valid = assets >= liabilities
    return {
        "valid": valid,
        "description": "Total Assets should be greater than or equal to Total Liabilities."
    }