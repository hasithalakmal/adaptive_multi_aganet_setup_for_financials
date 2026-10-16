def process(*args):
    try:
        total=sum(float(x) for x in args)
        return {"valid":True,"description":f"Calculated sum = {total}"}
    except Exception as e:
        return {"valid":False,"description":str(e)}