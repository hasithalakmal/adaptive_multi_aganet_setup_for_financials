def process(*args):
    rev = args[0] if args else None
    try:
        val = float(rev)
        valid = val > 0
        desc = "Revenue is positive" if valid else "Revenue must be a positive number"
    except Exception:
        valid = False
        desc = "Revenue must be a numeric value"
    return {"valid": valid, "description": desc}