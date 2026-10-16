def process(*args):
    try:
        val = float(args[0])
    except Exception:
        return {"valid": False, "description": "Invalid number"}
    if 1e6 <= val <= 5e12:
        return {"valid": True, "description": "Value within realistic market cap range"}
    return {"valid": False, "description": f"Value {val} outside realistic range (1M‑5T USD)"}