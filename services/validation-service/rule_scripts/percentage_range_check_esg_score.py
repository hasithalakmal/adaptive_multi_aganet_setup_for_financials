def process(*args):
    esg_score=args[0]
    try:
        val=float(esg_score)
    except Exception:
        return{"valid":False,"description":"ESG score not numeric"}
    if 0<=val<=100:
        return{"valid":True,"description":"ESG score within range"}
    return{"valid":False,"description":"ESG score out of range"}