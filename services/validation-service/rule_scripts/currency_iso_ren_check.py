import re
def process(reporting_currency):
    if not isinstance(reporting_currency, str):
        return {"valid": False, "description": "Reporting currency must be a string."}
    code = reporting_currency.strip().upper()
    if re.fullmatch(r"[A-Z]{3}", code):
        return {"valid": True, "description": "Valid ISO 4217 alphabetic code."}
    return {"valid": False, "description": "Must be a 3-letter alphabetic ISO 4217 code."}