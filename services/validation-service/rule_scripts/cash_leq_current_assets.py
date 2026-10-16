def process(cash_m_usd, current_assets_m_usd):
    valid = cash_m_usd <= current_assets_m_usd
    return {"valid": valid, "description": "Cash and equivalents should not exceed current assets"}