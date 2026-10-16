import re

def process(*args):
    d = args[0]
    if not isinstance(d, str):
        return {"valid": False, "description": "Input must be a string"}
    m = re.match(r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$", d)
    if m:
        month = int(m.group(2))
        return {"valid": month in [6, 9, 12, 3], "description": f"Month {month} in standard fiscal year ends"}
    return {"valid": False, "description": "Invalid date format"}
