def process(sector_code):
    try:
        value = int(sector_code)
        if 1 <= value <= 999:
            return {"valid": True, "description": "Valid sector code."}
        else:
            return {"valid": False, "description": "Sector code out of range (1-999)."}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Sector code must be a positive integer."}