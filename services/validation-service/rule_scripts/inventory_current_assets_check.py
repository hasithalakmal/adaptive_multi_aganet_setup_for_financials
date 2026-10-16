def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments"}
    inv, cur = args
    try:
        inv=float(inv); cur=float(cur)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    if inv>cur:
        return {"valid":False,"description":"inventory_m_usd exceeds current_assets_m_usd"}
    return {"valid":True,"description":"Valid"}