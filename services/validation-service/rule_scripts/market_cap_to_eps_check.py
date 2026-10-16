import math
def process(market_cap_b_usd, eps_diluted, shares_diluted_m):
    if any(v is None or (isinstance(v, float) and math.isinf(v)) for v in [market_cap_b_usd, eps_diluted, shares_diluted_m]):
        return {"valid": False, "description": "Missing values detected"}
    try:
        market_cap_b_usd = float(market_cap_b_usd)
        eps_diluted = float(eps_diluted)
        shares_diluted_m = float(shares_diluted_m)
        implied_market_cap_b_usd = (eps_diluted * shares_diluted_m) / 1000.0
        if abs(implied_market_cap_b_usd) < 1e-6:
            return {"valid": True, "description": "Market cap approximately EPS*Shares (near zero)"}
        diff_pct = abs(market_cap_b_usd - implied_market_cap_b_usd) / abs(implied_market_cap_b_usd) * 100
        valid = diff_pct <= 50.0
        return {"valid": valid, "description": f"Market cap diff from EPS*Shares: {diff_pct:.1f}%"}
    except Exception as e:
        return {"valid": False, "description": f"Calculation error: {e}"}