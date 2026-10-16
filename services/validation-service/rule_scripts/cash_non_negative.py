# type: () -> dict
def process(*args):
    val = args[0] if args else 0
    try:
        num = float(val)
        if num == num:  # not NaN
            valid = num >= 0
            return {"valid": valid, "description": "Cash on hand is non-negative" if valid else "Cash on hand is negative"}
        return {"valid": False, "description": "Cash on hand is not a valid number"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Cash on hand is not a valid number"}