def process(*args):
    try:
        employees, shares_basic_m = args
        if shares_basic_m==0:
            return {"valid":False,"description":"shares_basic_m cannot be zero"}
        ratio = employees/(shares_basic_m*1000)
        if 0<=ratio<=10:
            return {"valid":True,"description":"ratio within plausible range"}
        return {"valid":False,"description":f"ratio {ratio:.2f} out of range 0‑10 per 1000 shares"}
    except Exception as e:
        return {"valid":False,"description":str(e)}