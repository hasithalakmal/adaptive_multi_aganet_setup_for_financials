def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments"}
    net_income, revenue = args
    try:
        if revenue==0:
            return {"valid":False,"description":"Revenue zero leads to undefined margin"}
        margin = net_income/revenue
        if -1<=margin<=1:
            return {"valid":True,"description":"Margin within acceptable range"}
        return {"valid":False,"description":"Margin out of range"}
    except Exception as e:
        return {"valid":False,"description":f"Error: {e}"}