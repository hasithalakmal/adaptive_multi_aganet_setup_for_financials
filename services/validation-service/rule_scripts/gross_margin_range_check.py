def process(*args):
    try:
        gm=args[0]
        if isinstance(gm,(int,float)) and 0<=gm<=1:
            return {"valid":True,"description":"gross margin within 0-1"}
        return {"valid":False,"description":"gross margin out of range (0-1)"}
    except Exception:
        return {"valid":False,"description":"invalid input"}