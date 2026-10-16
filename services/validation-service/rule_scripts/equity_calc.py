def process(total_assets_m_usd, total_liabilities_m_usd):
    expected_equity = total_assets_m_usd - total_liabilities_m_usd
    return {
        "valid": True,
        "description": f"Expected equity: {expected_equity}"
    }