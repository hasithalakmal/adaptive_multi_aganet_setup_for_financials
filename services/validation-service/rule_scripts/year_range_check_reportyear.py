import datetime

def process(*args):
    try:
        year = int(args[0])
    except Exception:
        return {"valid": False, "description": "reportyear must be an integer"}
    cur = datetime.datetime.now().year
    if 1900 <= year <= cur:
        return {"valid": True, "description": "reportyear is within the valid range"}
    return {"valid": False, "description": f"reportyear {year} out of range 1900-{cur}"}