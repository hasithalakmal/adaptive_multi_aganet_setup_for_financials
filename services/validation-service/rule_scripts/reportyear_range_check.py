import datetime

def process(*args):
    # Expect a single argument: reportyear
    if not args:
        return {"valid": False, "description": "No input provided"}
    year=args[0]
    try:
        yr=int(year)
    except Exception:
        return {"valid": False, "description": f"Invalid year value: {year}"}
    cur=datetime.datetime.now().year
    if 1900<=yr<=cur:
        return {"valid": True, "description": "Year within acceptable range"}
    return {"valid": False, "description": f"Year {yr} out of range (1900-{cur})"}