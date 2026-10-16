def process(market_cap_b_usd, equity_m_usd):
    if not isinstance(market_cap_b_usd, (int, float)) or market_cap_b_usd <= 0:
        return {"valid": False, "description": "market_cap_b_usd must be a positive number"}
    if not isinstance(equity_m_usd, (int, float)) or equity_m_usd <= 0:
        return {"valid": False, "description": "equity_m_usd must be a positive number"}
    mc_b = market_cap_b_usd
    eq_m = equity_m_usd
    ratio = mc_b * 1000 / eq_m
    if not (0.01 <= ratio <= 1000):
        return {"valid": False, "description": f"Plausible market-to-equity ratio violated (ratio={ratio:.2f})"}
    return {"valid": True, "description": "market cap and equity within plausible range"}