def process(*args):
    try:
        yr=int(args[0])
    except Exception:
        return {"valid":False,"description":"not an integer"}
    if 1900<=yr<=2100:
        return {"valid":True,"description":"valid"}
    return {"valid":False,"description":"out of range"}