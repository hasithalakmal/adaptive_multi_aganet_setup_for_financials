import re

def process(*args):
    c = args[0] if len(args) > 0 else ""
    ok = isinstance(c, str) and re.fullmatch(r"[A-Z]{3}", c) is not None
    return {"valid": ok, "description": (f"Valid ISO 4217 currency code: {c}" if ok else f"Invalid currency code: {c}")}