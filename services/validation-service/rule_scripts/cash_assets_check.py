def process(cash_m_usd, inventory_m_usd, receivables_m_usd, current_assets_m_usd):
    is_valid = (cash_m_usd + inventory_m_usd + receivables_m_usd) <= current_assets_m_usd
    return {"valid": is_valid, "description": "Cash, Inventory, and Receivables within Current Assets"}
