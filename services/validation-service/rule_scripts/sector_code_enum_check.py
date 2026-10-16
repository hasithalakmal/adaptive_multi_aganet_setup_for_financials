"""Validate sector_code is an integer within recognized range 1-30."""


def process(*args):
    sector_code = args[0]
    if not isinstance(sector_code, int) or isinstance(sector_code, bool):
        return {"valid": False, "description": "sector_code must be an integer"}
    if not 1 <= sector_code <= 30:
        return {"valid": False, "description": "sector_code must be within range 1-30"}
    return {"valid": True, "description": "Valid sector code"}