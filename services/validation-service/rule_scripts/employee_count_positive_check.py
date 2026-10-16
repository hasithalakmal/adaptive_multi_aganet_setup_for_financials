def process(*args):
    employees=args[0]
    try:
        val=int(employees)
        valid=val>0
    except Exception:
        valid=False
    return {"valid":valid,"description":f"Employee count must be greater than zero, got {employees}"}
