import re

def process(sector_code):
    # Heuristic: sector_code should be a 2-5 uppercase alphanumeric code
    # Optionally allowing a hyphen, e.g., "BT-1", "FIN-20", "MANUF"
    if not isinstance(sector_code, str):
        return {"valid": False, "description": "sector_code must be a string"}
    if not re.match(r'^[A-Z0-9]{2,5}(-[A-Z0-9]{1,4})?$', sector_code):
        return {"valid": False, "description": "sector_code does not match expected format (2-5 alphanumeric, optional hyphen separator)"}
    return {"valid": True, "description": "sector_code matches registry format heuristic"}