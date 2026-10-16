def process(reporting_currency):
    if not isinstance(reporting_currency, str):
        return {"valid": False, "description": "Currency code must be a string"}
    currency = reporting_currency.strip().upper()
    # Check basic format: 3 alphabetic characters
    if len(currency) != 3 or not currency.isalpha():
        return {"valid": False, "description": f"Currency code '{reporting_currency}' is not a valid 3-letter ISO 4217 code"}
    # Set of common valid ISO 4217 codes (subset for quick validation)
    common_codes = {'USD', 'EUR', 'GBP', 'JPY', 'CHF', 'AUD', 'CAD', 'CNY', 'INR', 'BRL'}
    if currency in common_codes:
        return {"valid": True, "description": f"Currency code '{currency}' is a valid ISO 4217 code"}
    # Fallback: accept any 3-letter alpha code as potentially valid
    return {"valid": True, "description": f"Currency code '{currency}' appears to be a valid ISO 4217 format"}