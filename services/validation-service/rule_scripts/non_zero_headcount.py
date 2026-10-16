def process(*args):
    headcount=args[0]
    if isinstance(headcount,(int,float)) and headcount>0:
        return {"valid":True,"description":""}
    return {"valid":False,"description":"headcount must be greater than zero"}
