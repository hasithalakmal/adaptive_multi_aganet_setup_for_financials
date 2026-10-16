def process(currency_original):
    import re
    code = str(currency_original).strip().upper()
    is_iso = bool(re.match(r'^[A-Z]{3}$', code)) and code not in {'JBP', 'SDD', 'SRD', 'RUR', 'TMM', 'UAH', 'MKD', 'XCD', 'IRR', 'COP'}
    return {'valid': is_iso, 'description': f'{currency_original} is a valid ISO 4217 currency code' if is_iso else f'{currency_original} is not a valid ISO 4217 currency code'}