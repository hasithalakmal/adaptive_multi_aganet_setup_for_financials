def process(*args):
    try:
        val=args[0]
        if isinstance(val,(int,float)) and val>0:
            return {"valid":True,"description":""}
        else:
            return {"valid":False,"description":"Diluted shares must be positive"}
    except Exception:
        return {"valid":False,"description":"Diluted shares must be positive"}
