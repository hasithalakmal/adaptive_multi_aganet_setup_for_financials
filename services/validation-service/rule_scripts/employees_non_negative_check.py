def process(*args):
    # Expect a single argument: employees count
    try:
        employees = args[0]
    except IndexError:
        return {"valid": False, "description": "Missing employees argument"}
    # Validate numeric and non‑negative
    if isinstance(employees, (int, float)) and employees >= 0:
        return {"valid": True, "description": "Employees count is non‑negative"}
    return {"valid": False, "description": f"Invalid employees count: {employees}"}
