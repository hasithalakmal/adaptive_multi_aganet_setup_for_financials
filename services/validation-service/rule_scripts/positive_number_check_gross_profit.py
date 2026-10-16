def process(*args):
    val=args[0]
    try:
        num=float(val)
        valid=num>0
        return {"valid":valid,"description":"Gross profit is positive" if valid else "Gross profit must be positive"}
    except:
        return {"valid":False,"description":"Invalid input"}