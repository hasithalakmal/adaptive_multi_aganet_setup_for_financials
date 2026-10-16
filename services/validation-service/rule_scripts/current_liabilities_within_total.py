def process(current_liabilities_m_usd, total_liabilities_m_usd):
    valid = current_liabilities_m_usd is not None and total_liabilities_m_usd is not None and current_liabilities_m_usd <= total_liabilities_m_usd
    desc = "Current liabilities within total liabilities" if valid else "Current liabilities exceed total liabilities"
    return {"valid": valid, "description": desc}