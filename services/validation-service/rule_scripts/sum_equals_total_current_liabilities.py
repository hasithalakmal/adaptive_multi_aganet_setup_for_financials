def process(*args):
    try:
        s1,s2,s3=map(float,args)
    except Exception:
        return {"valid":False,"description":"non numeric input"}
    total=s1+s2+s3
    return {"valid":True,"description":f"Sum equals {total}"}
