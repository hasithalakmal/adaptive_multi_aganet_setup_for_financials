import re

def process(exchange, currency_reported, country):
    cty = (country or '').upper().strip()
    cur = (currency_reported or '').upper().strip()
    # Map country to a primary currency and a set of plausible currencies
    prim = {'US': 'USD', 'GB': 'GBP', 'DE': 'EUR', 'FR': 'EUR', 'IT': 'EUR', 'ES': 'EUR', 'NL': 'EUR', 'JP': 'JPY', 'CH': 'CHF', 'CA': 'CAD', 'AU': 'AUD'}
    plaus = {'US': {'USD'}, 'GB': {'GBP', 'EUR', 'USD', 'CHF'}, 'DE': {'EUR'}, 'FR': {'EUR'}, 'IT': {'EUR'}, 'ES': {'EUR'}, 'NL': {'EUR'}, 'JP': {'JPY', 'USD', 'EUR'}, 'CH': {'CHF', 'EUR', 'USD'}, 'CA': {'CAD', 'USD', 'EUR'}, 'AU': {'AUD', 'USD', 'EUR'}}
    p = prim.get(cty)
    s = plaus.get(cty)
    if not s:
        # unknown country, just check currency is a 3-letter code
        valid = bool(re.fullmatch(r'[A-Z]{3}', cur))
        desc = 'Unknown country; checked currency format only' + (f', 3-letter code valid' if valid else ', invalid 3-letter code')
    else:
        valid = cur in s
        pd_ = p or ''
        desc = f'{cty} primary currency: {pd_}; allowed: {sorted(s)}; reported: {cur}' + (' ok' if valid else ' NOT allowed')
    return {'valid': valid, 'description': desc}