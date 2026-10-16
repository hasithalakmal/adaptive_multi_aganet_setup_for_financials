def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    pbit, fc, pbt = args
    try:
        expected = float(pbit) - float(fc)
        actual = float(pbt)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    if abs(expected-actual) < 1e-6:
        return {"valid":True,"description":"Profit before tax matches calculation"}
    return {"valid":False,"description":f"Expected {expected}, got {actual}"}