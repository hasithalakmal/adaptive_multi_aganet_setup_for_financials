import re

def process(*args):
    val = args[0] if args else None
    ok = isinstance(val,str) and 3<=len(val)<=50 and re.fullmatch(r"[A-Za-z&\- ]+",val) is not None
    return {"valid": ok, "description": "Valid GICS sub‑industry" if ok else "Invalid GICS sub‑industry format"}