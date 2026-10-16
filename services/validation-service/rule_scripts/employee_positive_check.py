def process(*args):
    try:
        employees = args[0]
        valid = isinstance(employees, int) and employees > 0
        desc = "Valid" if valid else "Employees must be a positive integer greater than zero"
    except Exception:
        valid = False
        desc = "Invalid input"
    return {"valid": valid, "description": desc}