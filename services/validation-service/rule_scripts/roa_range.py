def process(*args):
    try:
        roa=float(args[0])
    except Exception:
        return {"valid":False,"description":"roa not a number"}
    if -1<=roa<=1:
        return {"valid":True,"description":"roa within range"}
    return {"valid":False,"description":"roa out of range"}