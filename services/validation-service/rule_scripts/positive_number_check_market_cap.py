def process(*args):
    market_cap_b_usd=args[0]
    try:
        value=float(market_cap_b_usd)
        valid=value>0
    except Exception:
        valid=False
    return{"valid":valid,"description":"Market capitalization must be positive"}