def process(cash_m_usd, current_assets_m_usd, total_assets_m_usd, total_liabilities_m_usd, equity_m_usd):
    if cash_m_usd is None or current_assets_m_usd is None or total_assets_m_usd is None or total_liabilities_m_usd is None or equity_m_usd is None:
        return {"valid": False, "description": "Missing values"}
    if not (isinstance(cash_m_usd, (int, float)) and isinstance(current_assets_m_usd, (int, float)) and isinstance(total_assets_m_usd, (int, float)) and isinstance(total_liabilities_m_usd, (int, float)) and isinstance(equity_m_usd, (int, float))):
        return {"valid": False, "description": "Non-numeric values"}
    if cash_m_usd < 0:
        return {"valid": False, "description": "Cash is negative"}
    if current_assets_m_usd < 0:
        return {"valid": False, "description": "Current assets are negative"}
    if cash_m_usd > current_assets_m_usd:
        return {"valid": False, "description": "Cash exceeds current assets"}
    total_liabilities_equity = total_liabilities_m_usd + equity_m_usd
    if abs(total_assets_m_usd - total_liabilities_equity) > 0.01:
        return {"valid": False, "description": "Assets do not equal liabilities plus equity"}
    return {"valid": True, "description": "Consistent"}
