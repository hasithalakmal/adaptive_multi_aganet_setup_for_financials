import re

def process(reporting_currency):
    code = reporting_currency.strip().upper() if isinstance(reporting_currency, str) else ''
    valid = bool(re.fullmatch(r'[^0-9]{3}', code))
    desc = f"Currency '{reporting_currency}' is {'a valid ISO 4217 code' if valid else 'not a valid ISO 4217 format (expected 3-letter code)'}"
    return {'valid': valid, 'description': desc}