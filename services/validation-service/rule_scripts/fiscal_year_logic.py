def process(*args):
    fy = args[0]
    if not isinstance(fy, int) or not (1900 <= fy <= 2100):
        return {"valid": False, "description": f"Fiscal year must be a 4-digit integer between 1900 and 2100, got {fy!r}"}
    return {"valid": True, "description": f"Fiscal year {fy} is a valid 4-digit integer in range 1900-2100"}