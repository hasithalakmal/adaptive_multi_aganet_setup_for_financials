def process(*args):
    short, long, total = args
    
    # Handle potential None or invalid values
    required = [short is not None, long is not None, total is not None]
    if not all(required):
        return {"valid": False, "description": "Missing required values"}
    
    try:
        s = float(short)
        l = float(long)
        t = float( total)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid numeric values"}
    
    is_valid = (s + l) <= t
    description = "Shortterm plus longterm debt within total liabilities" if is_valid else "Debt components exceed total liabilities"
    return {"valid": is_valid, "description": description}