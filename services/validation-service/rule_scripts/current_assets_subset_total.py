def process(current_assets_m_usd, total_assets_m_usd):
    valid = (current_assets_m_usd is not None and total_assets_m_usd is not None and current_assets_m_usd <= total_assets_m_usd)
    description = "Valid: Current Assets <= Total Assets" if valid else "Invalid: Current Assets > Total Assets"
    return {"valid": valid, "description": description}