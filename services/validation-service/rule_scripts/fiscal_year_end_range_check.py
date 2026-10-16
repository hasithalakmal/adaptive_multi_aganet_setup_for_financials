def process(*args):
    fiscal_year_end = args[0] if args else None
    try:
        year = int(fiscal_year_end)
    except Exception:
        return {"valid": False, "description": "Fiscal year end is not a valid integer."}
    if 1900 <= year <= 2100:
        return {"valid": True, "description": "Fiscal year end is within the acceptable range."}
    return {"valid": False, "description": f"Fiscal year {year} out of range (1900-2100)."}