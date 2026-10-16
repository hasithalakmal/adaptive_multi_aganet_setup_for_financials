def process(total_assets_m_usd, total_liabilities_m_usd, equity_m_usd):
    valid = (total_assets_m_usd >= total_liabilities_m_usd) and (equity_m_usd >= 0)
    desc = (f"Assets={total_assets_m_usd} >= Liabilities={total_liabilities_m_usd} and Equity={equity_m_usd} >= 0"\\) if valid else \"Validation failed\"
    return {"valid": valid, "description": desc}
