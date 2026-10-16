import re
def process(reporting_currency):
    if not isinstance(reporting_currency, str):
        return {"valid": False, "description": "reporting_currency must be a string"}
    code = reporting_currency.strip()
    valid = bool(re.fullmatch(r"[A-Z]{3}", code))
    desc = f"'{code}' is a valid ISO 4217 currency code" if valid else f"'{code}' is not a valid ISO 4217 currency code; expected 3 uppercase letters"
    return {"valid": valid, "description": desc}