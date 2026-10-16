def process(*args):
    ca, cl = args
    try:
        ca=float(ca); cl=float(cl)
    except Exception:
        return {"valid":False,"description":"Non‑numeric values"}
    if cl==0:
        return {"valid":False,"description":"Division by zero"}
    quick=(ca-0)/cl
    if quick>0.5:
        return {"valid":True,"description":f"Quick ratio {quick:.2f} > 0.5"}
    return {"valid":False,"description":f"Quick ratio {quick:.2f} <= 0.5"}
