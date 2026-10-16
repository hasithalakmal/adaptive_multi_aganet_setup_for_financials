def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments"}
    cur, non_cur = args
    try:
        cur_val = float(cur)
        non_cur_val = float(non_cur)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    total = cur_val + non_cur_val
    return {"valid":True,"description":f"Calculated total_assets={total}"}
