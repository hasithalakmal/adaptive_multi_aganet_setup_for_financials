def process(*args):
    net, assets = args
    try:
        net=float(net); assets=float(assets)
    except Exception:
        return {"valid":False,"description":"invalid numeric values"}
    if assets==0:
        return {"valid":False,"description":"total assets zero"}
    ratio=net/assets
    if 0<=ratio<=2:
        return {"valid":True,"description":"ratio within range"}
    return {"valid":False,"description":"ratio out of range"}
