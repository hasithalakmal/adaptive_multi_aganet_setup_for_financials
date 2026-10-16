def process(reporting_currency):
    valid = isinstance(reporting_currency, str) and len(reporting_currency) == 3 and reporting_currency.isalpha() and reporting_currency.isupper()
    return {"valid": valid, "description": "reporting_currency must be a 3-letter uppercase ISO 4217 currency code"}