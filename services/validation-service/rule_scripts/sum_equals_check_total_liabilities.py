def process(*args):
    if len(args) != 2:
        return {"valid": False, "description": "Expected 2 arguments: total_non_current_liabilities, total_current_liabilities"}
    try:
        total_non_current, total_current = args
        total = float(total_non_current) + float(total_current)
        return {"valid": True, "description": f"total_liabilities = {total}"}
    except Exception as e:
        return {"valid": False, "description": f"Error: {e}"}