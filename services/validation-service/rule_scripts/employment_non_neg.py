def process(employees):
    if isinstance(employees, bool) or not isinstance(employees, int):
        return {"valid": False, "description": "Employees must be an integer"}
    if employees < 0:
        return {"valid": False, "description": "Employees count must be non-negative"}
    return {"valid": True, "description": "Valid non-negative integer"}