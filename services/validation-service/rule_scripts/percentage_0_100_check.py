def process(*args):
    try:
        val = float(args[0])
    except Exception:
        return {"valid": False, "description": "tax_rate_pct is not a number"}
    if 0 <= val <= 100:
        return {"valid": True, "description": "tax_rate_pct within 0-100"}
    return {"valid": False, "description": f"tax_rate_pct out of range: {val}"}