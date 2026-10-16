def process(equity_m_usd, total_assets_m_usd):
    if total_assets_m_usd is not None and total_assets_m_usd < 0:
        return {"valid": False, "description": "Total assets are negative, indicating distressed company"}
    if equity_m_usd is None:
        return {"valid": True, "description": "Equity is None, assuming no data issue"}
    if equity_m_usd < 0:
        return {"valid": False, "description": "Negative equity for stable company is invalid"}
    return {"valid": True, "description": "Equity is non-negative, valid for stable companies"}