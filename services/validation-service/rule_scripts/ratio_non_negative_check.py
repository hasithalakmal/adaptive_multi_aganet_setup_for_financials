def process(total_assets, total_liabilities, shareholders_equity):
    """Validate that total_assets and total_liabilities are non-negative."""
    invalid = []
    for name, val in [('total_assets', total_assets), ('total_liabilities', total_liabilities)]:
        if not isinstance(val, (int, float)) or val < 0:
            invalid.append(name)
    if invalid:
        return {"valid": False, "description": f"Negative or invalid values for: {', '.join(invalid)}"}
    return {"valid": True, "description": "All values are non-negative"}