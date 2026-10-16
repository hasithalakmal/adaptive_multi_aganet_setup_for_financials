def process(rev, opinc):
    try:
        rev=float(rev); opinc=float(opinc)
    except Exception:
        return {"valid":False,"description":"Non‑numeric input"}
    if opinc<=rev:
        return {"valid":True,"description":"Check passed"}
    return {"valid":False,"description":"Operating income exceeds revenue"}
