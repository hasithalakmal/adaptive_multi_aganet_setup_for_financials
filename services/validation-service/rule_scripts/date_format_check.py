import re

# Accepts YYYY-MM-DD, DD/MM/YYYY, MM/DD/YYYY, DD-MM-YYYY
_PATTERNS = [
    r"^\d{4}-\d{2}-\d{2}$",
    r"^\d{2}/\d{2}/\d{4}$",
    r"^\d{2}-\d{2}-\d{4}$",
    r"^\d{4}/\d{2}/\d{2}$",
]

def process(*args):
    value = args[0]
    if value is None or str(value).strip() == "":
        return {"valid": False, "description": "Date value is null or empty"}
    s = str(value).strip()
    for pattern in _PATTERNS:
        if re.match(pattern, s):
            return {"valid": True, "description": "OK"}
    return {"valid": False, "description": f"Value '{s}' does not match a recognised date format (YYYY-MM-DD, DD/MM/YYYY, etc.)"}
