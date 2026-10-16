def process(*args):
    head=args[0] if args else None
    valid=isinstance(head,int) and 1<=head<=10000
    return {"valid":valid,"description":"headcount must be integer 1-10000"}