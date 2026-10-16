def process(sector):
    if not sector:
        return {"valid": False, "description": "Sector is empty or None."}
    
    if not isinstance(sector, str):
        return {"valid": False, "description": "Sector must be a string."}
    
    s = sector.strip()
    if not s:
        return {"valid": False, "description": "Sector is empty after trimming whitespace."}
    
    return {"valid": True, "description": "Sector is a valid, non-empty string."}