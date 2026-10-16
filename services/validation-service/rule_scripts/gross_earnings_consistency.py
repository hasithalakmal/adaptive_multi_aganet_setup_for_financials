def process(*args):
    if len(args)!=2: return {"valid":False,"description":"invalid number of args"}
    t,c=args
    try:
        t=float(t);c=float(c)
    except Exception:
        return {"valid":False,"description":"turnover and cost_of_sales must be numbers"}
    gross_expected=t-c
    return {"valid":True,"description":""}
