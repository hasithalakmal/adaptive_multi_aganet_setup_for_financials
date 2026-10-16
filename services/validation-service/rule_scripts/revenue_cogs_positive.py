def process(*args):
    try:
        revenue, cogs = args
        valid = revenue > 0 and cogs > 0
        return {"valid": valid, "description": f"Revenue={revenue}, COGS={cogs}"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid input"}