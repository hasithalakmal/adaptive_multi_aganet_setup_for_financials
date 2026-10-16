def process(headcount):
    try:
        val=int(headcount)
    except Exception:
        return {"valid":False,"description":"not an integer"}
    if val>0:
        return {"valid":True,"description":"valid"}
    return {"valid":False,"description":"not positive"}