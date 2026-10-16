import re

def process(*args):
    val=args[0] if args else ''
    if isinstance(val,str) and re.fullmatch(r"[A-Za-z0-9_]+", val):
        return {"valid":True,"description":"Identifier is valid."}
    return {"valid":False,"description":"Identifier contains invalid characters; only letters, numbers, and underscores are allowed."}