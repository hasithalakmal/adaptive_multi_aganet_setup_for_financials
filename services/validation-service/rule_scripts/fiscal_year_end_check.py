def process(*args):
    fiscalyearend = args[0] if args else None
    valid_ends = {'12-31', '06-30', '03-31', '09-30'}
    if isinstance(fiscalyearend, str) and fiscalyearend in valid_ends:
        return {"valid": True, "description": "Fiscal year end is a recognized last calendar day."}
    return {"valid": False, "description": f"Invalid fiscal year end: {fiscalyearend}. Expected one of {sorted(valid_ends)}."}