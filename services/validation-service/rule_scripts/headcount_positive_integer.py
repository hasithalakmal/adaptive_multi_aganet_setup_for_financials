import re

def process(headcount):
    # Check if it's an integer (allowing as int or numeric string)
    try:
        val = int(headcount)
    except (ValueError, TypeError):
        return {"valid": False, "description": f"Headcount must be an integer, got: {headcount}"}
    
    # Check if it's positive (> 0)
    if val <= 0:
        return {"valid": False, "description": f"Headcount must be positive, got: {val}"}
    
    return {"valid": True, "description": f"Valid positive integer headcount: {val}"}