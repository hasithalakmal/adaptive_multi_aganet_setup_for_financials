def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments"}
    cur, non_cur=args
    try:
        total=cur+non_cur
        return {"valid":True,"description":f"total_liabilities should be {total}"}
    except Exception as e:
        return {"valid":False,"description":str(e)}