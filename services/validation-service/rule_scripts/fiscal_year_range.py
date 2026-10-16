def process(*args):
    try:
        fy = int(args[0])
        if 1900 <= fy <= 2100:
            return {"valid": True, "description": f"Fiscal year {fy} is within range."}
        else:
            return {"valid": False, "description": f"Fiscal year {fy} is outside 1900-2100."}
    except (ValueError, IndexError):
        return {"valid": False, "description": "Invalid or missing fiscal year input."}