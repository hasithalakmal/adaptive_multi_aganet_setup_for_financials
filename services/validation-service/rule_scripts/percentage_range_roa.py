def process(*args):
    try:
        roa = float(args[0])
    except (ValueError, TypeError, IndexError):
        return {"valid": False, "description": "ROA must be a number"}
    if -100 <= roa <= 100:
        return {"valid": True, "description": "ROA within range"}
    return {"valid": False, "description": "ROA out of range (-100% to 100%)"}