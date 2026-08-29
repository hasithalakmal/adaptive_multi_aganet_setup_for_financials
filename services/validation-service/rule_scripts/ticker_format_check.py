import re

def process(*args):
    value = args[0]
    if value is None or str(value).strip() in ("", "nan", "NaN", "null", "Null", "NULL", "None"):
        return {"valid": True, "description": "Skipped (null value)"}
    ticker = str(value).strip()
    # Allow 1-10 chars: alphanumeric, dots, hyphens
    if re.fullmatch(r"[A-Za-z0-9.\-]{1,10}", ticker):
        return {"valid": True, "description": "OK"}
    return {"valid": False, "description": f"Ticker '{ticker}' does not match expected format (1-10 alphanumeric/dot/hyphen chars)"}
