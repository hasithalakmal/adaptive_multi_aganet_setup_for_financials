def process(*args):
    employees=args[0]
    valid=employees>0
    return {"valid":valid,"description":"employees must be >0" if not valid else ""}
