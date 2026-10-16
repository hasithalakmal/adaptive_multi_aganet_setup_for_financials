def process(*args):
    if len(args)!=2:
        return {"valid":False,"description":"Expected 2 arguments"}
    assets, liab = args
    try:
        a=float(assets); l=float(liab)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    if l==0:
        return {"valid":False,"description":"Division by zero"}
    ratio=a/l
    if 0.5<=ratio<=5:
        return {"valid":True,"description":"Current ratio within range"}
    return {"valid":False,"description":f"Current ratio {ratio:.2f} out of range (0.5‑5)"}