def process(market_cap_usd_m, shares_outstanding_m):
    valid = True
    desc = "Market cap consistent with shares outstanding"
    if market_cap_usd_m is not None and shares_outstanding_m is not None:
        if market_cap_usd_m < 0 or shares_outstanding_m <= 0:
            valid = False
            desc = "Market cap negative or shares outstanding not positive"
        else:
            implied_price = market_cap_usd_m / shares_outstanding_m
            if implied_price < 0.01 or implied_price > 100000:
                valid = False
                desc = f"Implied price {implied_price:.2f} USD out of plausible range"
    return {"valid": valid, "description": desc}
