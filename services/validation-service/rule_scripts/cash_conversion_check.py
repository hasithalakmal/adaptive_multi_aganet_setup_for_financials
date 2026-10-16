def process(cash_m_usd, total_assets_m_usd):
    try:
        cash = float(cash_m_usd)
        assets = float(total_assets_m_usd)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid numeric input"}

    if cash < 0:
        return {"valid": False, "description": "Cash conversion is negative"}
    if assets >= 0 and cash > assets:
        return {"valid": False, "description": "Cash exceeds total assets"}
    return {"valid": True, "description": "Cash conversion is reasonable"}