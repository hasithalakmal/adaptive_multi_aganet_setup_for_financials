def process(*args):
    if len(args)<3:
        return {"valid":False,"description":"missing arguments"}
    before, tax, after = args[:3]
    try:
        expected = float(before)-float(tax)
    except Exception:
        return {"valid":False,"description":"invalid numeric values"}
    if abs(float(after)-expected)<1e-6:
        return {"valid":True,"description":"profit after tax matches expectation"}
    return {"valid":False,"description":"profit after tax mismatch"}
