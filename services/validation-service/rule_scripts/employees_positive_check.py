def process(*args):
    # Expect a single argument: employees count
    if not args:
        return {"valid": False, "description": "Missing employees value"}
    employees = args[0]
    try:
        val = int(employees)
    except Exception:
        return {"valid": False, "description": "Employees is not an integer"}
    if val < 0:
        return {"valid": False, "description": "Employees cannot be negative"}
    return {"valid": True, "description": "Employees count is valid"}