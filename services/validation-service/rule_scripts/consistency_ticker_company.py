import re

def process(ticker, companyname):
    if not companyname or not ticker:
        return {"valid": False, "description": "Missing inputs"}
    t = str(ticker).strip().upper()
    c = str(companyname).strip()
    first = c.split()[0] if c else ""
    if len(t) <= len(first) and t in [x.upper() for x in c.split()] + [first[:len(t)].upper()]:
        return {"valid": True, "description": "Ticker matches company name prefix or word"}
    val = t.startswith(first[:len(t)].upper()) if first else False
    return {"valid": bool(val), "description": "Ticker consistent with company name abbreviation"}