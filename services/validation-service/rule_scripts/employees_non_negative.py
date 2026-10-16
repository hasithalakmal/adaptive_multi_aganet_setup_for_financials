def process(*args):
    # Expect one argument: employees count
    if len(args)!=1:
        return {"valid":False,"description":"Expected 1 argument"}
    employees=args[0]
    try:
        val=int(employees)
    except Exception:
        return {"valid":False,"description":"Employees must be an integer"}
    if val<0:
        return {"valid":False,"description":"Employees count cannot be negative"}
    return {"valid":True,"description":"Valid"}