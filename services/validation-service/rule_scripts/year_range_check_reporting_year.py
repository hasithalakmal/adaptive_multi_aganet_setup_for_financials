def process(*args):
    try:
        y=int(args[0])
    except Exception:
        return {"valid":False,"description":"reporting_year not an integer"}
    if 1900<=y<=2100:
        return {"valid":True,"description":"ok"}
    return {"valid":False,"description":"reporting_year out of range 1900-2100"}