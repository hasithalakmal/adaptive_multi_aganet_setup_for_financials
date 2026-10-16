def process(*args):
    # args: pe_ratio
    pe = args[0] if args else None
    if pe is None:
        return {"valid": True, "description": "PE ratio not provided"}
    try:
        val = float(pe)
    except Exception:
        return {"valid": False, "description": "PE ratio not a number"}
    if val < 0:
        return {"valid": False, "description": "PE ratio negative"}
    return {"valid": True, "description": "PE ratio valid"}