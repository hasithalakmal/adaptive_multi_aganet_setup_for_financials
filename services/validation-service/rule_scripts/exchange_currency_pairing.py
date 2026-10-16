def process(exchange, currency_original, fx_rate_to_usd):
    valid = True
    description = []
    if not isinstance(fx_rate_to_usd, (int, float)): valid = False; description.append('FX rate not numeric')
    elif fx_rate_to_usd <= 0: valid = False; description.append('FX rate must be positive')
    if currency_original is None or len(str(currency_original)) != 3: valid = False; description.append('Invalid currency format')
    expected = {'USD', 'EUR', 'GBP', 'JPY', 'CHF', 'AUD', 'CAD'}
    if currency_original and str(currency_original).upper() not in expected: 
        if not isinstance(exchange, str) or len(exchange) < 3: valid = False; description.append('Unknown exchange/currency pairing')
    desc = 'All checks passed' if valid else '; '.join(description)
    return {"valid": valid, "description": desc}