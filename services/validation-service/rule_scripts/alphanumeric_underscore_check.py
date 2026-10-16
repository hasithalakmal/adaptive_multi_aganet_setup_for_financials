import re

def process(*args):
    val = args[0] if args else ''
    ok = isinstance(val, str) and bool(re.fullmatch(r"[A-Za-z0-9_]+", val))
    return {"valid": ok, "description": "contains only letters, numbers, and underscores"}