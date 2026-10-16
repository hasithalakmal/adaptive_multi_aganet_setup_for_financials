import re

def process(reporting_currency):
    valid = bool(re.fullmatch(r"[A-Z]{3}", reporting_currency or ""))
    description = f"{reporting_currency} is a valid ISO 4217 alpha-3 code" if valid else f"{reporting_currency} is not a valid ISO 4217 alpha-3 code"
    return {"valid": valid, "description": description}