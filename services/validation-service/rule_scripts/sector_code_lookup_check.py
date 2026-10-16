def process(*args):
    sector_code = args[0] if args else None
    # simple heuristic: allow alphanumeric codes of length 3-5 and a few known examples
    allowed = {'A01', 'B02', 'C03', 'D04', 'E05'}
    valid = False
    if isinstance(sector_code, str):
        if 3 <= len(sector_code) <= 5 and sector_code.isalnum():
            valid = sector_code in allowed
    desc = 'sector_code is valid' if valid else 'sector_code not found in approved taxonomy'
    return {"valid": valid, "description": desc}