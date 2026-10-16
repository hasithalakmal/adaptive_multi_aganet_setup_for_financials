import re

def process(index):
    if not index or not str(index).strip():
        return {"valid": False, "description": "Index field is empty"}
    
    # Check for standard index patterns
    index_str = str(index).strip().lower()
    
    # Common patterns: all caps, mixed case, with numbers, chemical formulas
    
    # Check if it contains only valid characters (letters, numbers, some special chars)
    if not re.match(r'^[a-zA-Z0-9_\-\.]{1,30}$', index_str):
        return {"valid": False, "description": "Index contains invalid characters"}
    
    # Check if it's not just a single digit or number
    if re.match(r'^[0-9]+$', index_str) and len(index_str) > 3:
        return {"valid": False, "description": "Index appears to be a number, not a name"}
    
    # Check for common index patterns
    if index_str.isalpha() or re.match(r'^[a-z]+[0-9]*$', index_str) or re.match(r'^\d*[a-z]*\d*$', index_str):
        return {"valid": True, "description": f"Index '{index}' appears to be a valid index name"}
    
    # If it has mixed case and some numbers, could be valid (like 'B2-4')
    if re.match(r'^[a-z0-9_\-\.]+$', index_str) and len(index_str) <= 30:
        return {"valid": True, "description": f"Index '{index}' appears to be a valid index name"}
    
    return {"valid": False, "description": f"Index '{index}' doesn't match standard patterns"}