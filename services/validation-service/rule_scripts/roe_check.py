def process(*args):
    try:
        net, equity = map(float, args)
    except Exception:
        return {"valid":False,"description":"invalid numeric inputs"}
    if equity==0:
        return {"valid":False,"description":"total_equity_usd_m cannot be zero"}
    ratio=net/equity
    if 0<=ratio<=2:
        return {"valid":True,"description":"ratio within 0-200%"}
    return {"valid":False,"description":"ratio out of bounds"}