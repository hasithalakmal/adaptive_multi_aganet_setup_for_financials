import re

def process(*args):
    try:
        om = float(args[0])
    except Exception:
        return {"valid": False, "description": "OM is not a number"}
    if 0 <= om <= 1:
        return {"valid": True, "description": ""}
    return {"valid": False, "description": "OM out of bounds"}