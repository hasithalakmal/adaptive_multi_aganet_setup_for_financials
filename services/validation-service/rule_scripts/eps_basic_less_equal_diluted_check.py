def process(*args):
    eps_basic, eps_diluted = args
    try:
        basic=float(eps_basic)
        diluted=float(eps_diluted)
    except Exception:
        return {"valid":False,"description":"Non-numeric EPS values"}
    if basic<=diluted:
        return {"valid":True,"description":"Basic EPS <= Diluted EPS"}
    return {"valid":False,"description":"Basic EPS > Diluted EPS"}
