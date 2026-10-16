def process(current_assets_m_usd, current_liabilities_m_usd):
    if not isinstance(current_assets_m_usd, (int, float)) or not isinstance(current_liabilities_m_usd, (int, float)): raise ValueError('Both inputs must be numeric')
    if current_assets_m_usd < 0 or current_liabilities_m_usd < 0: raise ValueError('Current Assets and Liabilities must be non-negative')
    working_capital = current_assets_m_usd - current_liabilities_m_usd
    if working_capital < 0:
        return {"valid": False, "description": "Negative working capital detected. Current assets are less than current liabilities."}
    else:
        return {"valid": True, "description": "Valid working capital. Current assets exceed current liabilities."}