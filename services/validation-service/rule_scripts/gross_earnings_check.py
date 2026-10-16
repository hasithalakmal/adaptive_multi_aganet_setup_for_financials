def process(*args):
    turnover,cost_of_sales=args
    try:
        gross=turnover-cost_of_sales
    except Exception:
        return {"valid":False,"description":"invalid input types"}
    if gross>=0:
        return {"valid":True,"description":"gross earnings match"}
    return {"valid":False,"description":"gross earnings mismatch"}
