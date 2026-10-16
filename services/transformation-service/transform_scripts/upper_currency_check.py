def process(currency_reported):
    if isinstance(currency_reported, str):
        normalized = currency_reported.upper()
        if len(normalized) == 3 and normalized.isalpha():
            return {"outputs": {"currency_reported": normalized}}
        return {"outputs": {"currency_reported": currency_reported}}
    return {"outputs": {"currency_reported": currency_reported}}