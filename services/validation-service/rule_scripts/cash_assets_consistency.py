def process(*args):
    cash_m_usd = args[0]
    current_assets_m_usd = args[1]
    if cash_m_usd is None or current_assets_m_usd is None:
        description = "One or both values are None."
        return {"valid": False, "description": description}
    valid = cash_m_usd <= current_assets_m_usd
    description = f"Cash_m_usd ({cash_m_usd}) {'<=' if valid else '>'} current_assets_m_usd ({current_assets_m_usd})."
    return {"valid": valid, "description": description}