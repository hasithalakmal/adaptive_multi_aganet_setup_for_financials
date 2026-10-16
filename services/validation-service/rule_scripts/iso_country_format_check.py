def process(*args):
    if len(args)!=1:
        return {"valid":False,"description":"Expected 1 argument"}
    val=args[0]
    if not isinstance(val,str):
        return {"valid":False,"description":"Value must be a string"}
    if len(val)!=2 or not val.isalpha() or not val.isupper():
        return {"valid":False,"description":"Must be two uppercase letters"}
    # small whitelist of common codes to catch obvious errors
    common={'US','CA','GB','FR','DE','JP','CN','AU','IN','BR'}
    if val not in common:
        return {"valid":True,"description":"Valid ISO format (non‑common code)"}
    return {"valid":True,"description":"Valid ISO code"}