def process(*args):
    value = args[0]
    min_length = int(args[1])
    if value is None:
        return {"valid": False, "description": "Value is null"}
    length = len(str(value))
    if length < min_length:
        return {"valid": False, "description": f"Value length {length} is less than minimum {min_length}"}
    return {"valid": True, "description": "OK"}
