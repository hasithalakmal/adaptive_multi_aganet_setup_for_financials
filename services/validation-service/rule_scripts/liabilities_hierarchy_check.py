def process(current_liabilities_m_usd, total_liabilities_m_usd):
    try:
        cl = float(current_liabilities_m_usd)
        tl = float(total_liabilities_m_usd)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid numeric input"}
    if cl <= tl:
        return {"valid": True, "description": "Current Liabilities <= Total Liabilities"}
    else:
        return {"valid": False, "description": "Current Liabilities exceed Total Liabilities"}
