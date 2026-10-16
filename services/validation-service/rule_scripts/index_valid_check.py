def process(*args):
    if not args:
        return {"valid": False, "description": "No input provided"}
    index = args[0]
    allowed = {"SP500", "DJI", "NASDAQ"}
    if isinstance(index, str) and index.upper() in allowed:
        return {"valid": True, "description": "Index is valid"}
    return {"valid": False, "description": f"Invalid index: {index}"}