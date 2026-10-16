def process(shares_basic_m, shares_diluted_m):
    try:
        basic=float(shares_basic_m)
        diluted=float(shares_diluted_m)
    except Exception:
        return {"valid":False,"description":"Inputs must be numeric"}
    if basic>=diluted:
        return {"valid":True,"description":"Basic shares >= diluted shares"}
    return {"valid":False,"description":"Basic shares < diluted shares"}
