def process(sector_code):
    try:
        code = int(sector_code)
        if 1 <= code <= 999:
            return {"valid": True, "description": "Valid sector code"}
        return {"valid": False, "description": "Sector code out of range 1-999"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Sector code is not a valid integer"}