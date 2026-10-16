def process(current_assets_m_usd, total_assets_m_usd):
    valid = current_assets_m_usd <= total_assets_m_usd
    return {
        "valid": valid,
        "description": f"Current assets ({current_assets_m_usd} M USD) should be <= total assets ({total_assets_m_usd} M USD)"
    }