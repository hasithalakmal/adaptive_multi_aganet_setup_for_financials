def process(*args):
    val = args[0]
    try:
        num = float(val)
        if num < 0:
            return {"valid": False, "description": "Negative operating cash flow: negative value detected"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid operating cash flow: cannot parse number"}
    return {"valid": True, "description": "Operating cash flow is non-negative"}