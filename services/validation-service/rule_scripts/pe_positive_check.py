def process(*args):
    pe = args[0] if args else None
    try:
        val = float(pe)
        valid = val>0
        desc = "PE is positive" if valid else "PE must be > 0"
    except Exception:
        valid=False
        desc="PE is not a number"
    return {"valid":valid,"description":desc}