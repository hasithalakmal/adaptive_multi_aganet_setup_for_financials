def process(*args):
    if len(args)!=4:
        return {"valid":False,"description":"Invalid number of arguments"}
    net, op, inv, fin = args
    expected = op + inv + fin
    if net==expected:
        return {"valid":True,"description":"Consistent"}
    return {"valid":False,"description":f"Expected {expected}, got {net}"}