import math
def process(*args):
    market_cap, shares = args
    checks = []

    # Rule: market_cap should be positive if present
    if market_cap is not None:
        if market_cap < 0:
            checks.append("Market Cap must be non-negative")
        if not math.isfinite(market_cap):
            checks.append("Market Cap must be finite")

    # Rule: shares_outstanding (in millions) should be positive if present
    if shares is not None:
        if shares <= 0:
            checks.append("Shares Outstanding (M) must be positive")
        if not math.isfinite(shares):
            checks.append("Shares Outstanding (M) must be finite")

    # If both present, market_cap should be not wildly divergent from shares (sanity)
    # We could add a check that market_cap / shares gives a reasonable share price
    if market_cap is not None and shares is not None and shares > 0:
        implied_price = market_cap / shares  # in USD
        if implied_price <= 0 or implied_price > 1e6:
            checks.append("Implied Share Price (Market Cap / Shares) is out of reasonable range (0, 1,000,000] USD")

    valid = len(checks) == 0
    description = "Validation passed" if valid else "; ".join(checks)
    return {"valid": valid, "description": description}