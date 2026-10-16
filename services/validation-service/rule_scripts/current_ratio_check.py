def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments"}
    assets, liabilities = args
    try:
        assets = float(assets)
        liabilities = float(liabilities)
    except Exception:
        return {"valid":False,"description":"Non-numeric inputs"}
    if liabilities==0:
        return {"valid":False,"description":"Liabilities cannot be zero"}
    ratio = assets/liabilities
    valid = 0.5<=ratio<=5
    desc = f"Current ratio {ratio:.2f} is {'within' if valid else 'outside'} the realistic range (0.5‑5)."
    return {"valid":valid,"description":desc}