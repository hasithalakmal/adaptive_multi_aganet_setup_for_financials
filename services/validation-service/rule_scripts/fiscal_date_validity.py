import re
from datetime import datetime, date

def process(*args):
    val = args[0]
    if not isinstance(val, str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', val):
        return {"valid": False, "description": "Invalid format: expected YYYY-MM-DD"}
    try:
        y, m, d = map(int, val.split('-'))
        dt = date(y, m, d)
    except ValueError:
        return {"valid": False, "description": "Not a valid calendar date"}
    if not (2000 <= y <= 2030):
        return {"valid": False, "description": f"Year {y} outside range 2000-2030"}
    return {"valid": True, "description": "Valid fiscal year end date"}