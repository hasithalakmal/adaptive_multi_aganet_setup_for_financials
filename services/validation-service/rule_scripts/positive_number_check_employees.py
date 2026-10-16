def process(*args):
    employees=args[0]
    if isinstance(employees,int) and employees>0:
        return {"valid":True,"description":""}
    else:
        return {"valid":False,"description":"Employees must be a positive integer"}
