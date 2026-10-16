def process(*args):
    try:
        gm, om, nm = args
    except Exception:
        return {"valid":False,"description":"Expected three arguments"}
    for val,name in [(gm,'gm'),(om,'om'),(nm,'nm')]:
        if not isinstance(val,(int,float)):
            return {"valid":False,"description":f"{name} not numeric"}
        if not (0<=val<=1):
            return {"valid":False,"description":f"{name} out of range [0,1]"}
    return {"valid":True,"description":"All margins within [0,1]"}
