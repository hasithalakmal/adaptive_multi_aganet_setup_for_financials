def process(currency_original, fx_rate_to_usd):
    currency = str(currency_original).strip().upper()
    rate = float(fx_rate_to_usd) if not isinstance(fx_rate_to_usd, (int, float)) else fx_rate_to_usd
    if currency == 'USD':
        valid = abs(rate - 1.0) < 1e-9
        desc = "USD currency with fx_rate_to_usd %.4f (expected 1.0)" % rate
    else:
        valid = rate > 0 and rate < 10000
        desc = "%s currency with fx_rate_to_usd %.4f (must be positive and reasonable)" % (currency, rate)
    return {"valid": valid, "description": desc}