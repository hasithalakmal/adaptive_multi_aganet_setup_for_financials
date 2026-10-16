def process(*args):
    td, tl = args
    if td is None or tl is None:
        td = 0.0 if td is None else td
        tl = 0.0 if tl is None else tl
    try:
        td = float(td)
        tl = float(tl)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric input"}
    valid = td <= tl
    desc = "Total Debt is within Total Liabilities" if valid else "Total Debt exceeds Total Liabilities"
    return {"valid": valid, "description": desc}