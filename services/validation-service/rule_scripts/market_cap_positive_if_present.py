def process(*args):
    market_cap = args[0]
    valid = True
    desc = ''
    if market_cap is not None:
        if not isinstance(market_cap, (int, float)):
            valid = False
            desc = 'market_cap_usd_m is not numeric'
        elif market_cap <= 0:
            valid = False
            desc = 'market_cap_usd_m must be positive'
    return {'valid': valid, 'description': desc or 'valid'}