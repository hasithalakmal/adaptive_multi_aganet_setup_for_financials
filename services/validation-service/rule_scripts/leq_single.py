def process(*args):
    if len(args)!=1:
        return {"valid":False,"description":"expected 1 field"}
    v=args[0]
    if isinstance(v,(int,float)) and not isinstance(v,bool):
        return {"valid":v<=1,"description":"1777<=1' }"}
    return {"valid":False,"description":"conversion check failure"}