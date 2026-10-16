def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    total=sum(a for a in args if isinstance(a,(int,float)))
    return {"valid":True,"description":f"Sum of components is {total}"}