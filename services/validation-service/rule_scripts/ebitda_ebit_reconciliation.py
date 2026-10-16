import re

def process(ebitda_usd_m, ebit_usd_m):
    if ebitda_usd_m is None or ebit_usd_m is None:
        return {"valid": False, "description": "Missing EBITDA or EBIT value"}
    try:
        diff = float(ebitda_usd_m) - float(ebit_usd_m)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Non-numeric input"}
    tolerance = 0.1
    valid = abs(diff) <= tolerance and (0 <= diff <= 500)
    desc = f"Implied D&A of {diff:.2f} is {'within' if valid else 'outside'} tolerance range [0, 500]"
    return {"valid": valid, "description": desc}
