def process(*args):
    try:
        score=args[0]
        if isinstance(score,(int,float)) and 0<=score<=100:
            return {"valid":True,"description":"esg_score within 0-100"}
        return {"valid":False,"description":"esg_score out of range"}
    except Exception:
        return {"valid":False,"description":"invalid input"}