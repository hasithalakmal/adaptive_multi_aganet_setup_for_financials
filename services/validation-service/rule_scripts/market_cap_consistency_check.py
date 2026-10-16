def process(*args):
    try:
        market_cap, shares = args
    except Exception:
        return {"valid": False, "description": "Expected 2 arguments"}
    if not isinstance(market_cap, (int, float)) or not isinstance(shares, (int, float)):
        return {"valid": False, "description": "Non-numeric input"}
    if shares <= 0 or market_cap <= 0:
        return {"valid": False, "description": "Shares and market cap must be positive"}
    price = market_cap / shares
    recomputed = shares * price
    diff = abs(recomputed - market_cap)
    # flag if discrepancy > 0.5% of market cap
    valid = diff <= 0.005 * market_cap
    desc = "consistent" if valid else f"discrepancy of {diff:.2e} USD"
    return {"valid": valid, "description": desc}