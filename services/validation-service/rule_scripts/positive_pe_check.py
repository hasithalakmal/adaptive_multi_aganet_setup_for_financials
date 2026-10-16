def process(*args):
    pe = args[0] if args else None
    try:
        val = float(pe)
        valid = val > 0
    except Exception:
        valid = False
    return {"valid": valid, "description": "PE must be a positive number"}