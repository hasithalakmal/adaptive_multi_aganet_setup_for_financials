def process(market_cap_usd_m, shares_outstanding_m):
    valid = False
    desc = ""
    try:
        mc = float(market_cap_usd_m)
        shares = float(shares_outstanding_m)
        if mc <= 0:
            desc = "Market cap must be positive"
        elif shares <= 0:
            desc = "Shares outstanding must be positive"
        else:
            price = mc * 1e6 / (shares * 1e6)
            if 1e-6 < price < 1e6:
                valid = True
                desc = "Valid: positive and plausible price ($" + format(price, '.2f') + ")"
            else:
                desc = "Implied share price too extreme: " + format(price, '.2f')
    except (ValueError, TypeError, ZeroDivisionError):
        desc = "Inputs must be numeric and non-zero shares"
    return {"valid": valid, "description": desc}