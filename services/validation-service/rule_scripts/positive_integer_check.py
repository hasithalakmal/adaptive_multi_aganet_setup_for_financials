def process(*args):
    try:
        val=int(args[0])
    except Exception:
        return {"valid":False,"description":"not an integer"}
    return {"valid":val>0,"description":"valid" if val>0 else "non‑positive integer"}
