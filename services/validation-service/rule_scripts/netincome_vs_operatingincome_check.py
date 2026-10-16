def process(*args):
    try:
        netincome, operatingincome = args
    except Exception:
        return {"valid":False,"description":"Incorrect number of arguments"}
    if netincome is None or operatingincome is None:
        return {"valid":False,"description":"Missing values"}
    try:
        valid = float(netincome) <= float(operatingincome)
    except Exception:
        return {"valid":False,"description":"Non-numeric values"}
    return {"valid":valid,"description":"netincome {} operatingincome".format('<=') if valid else 'netincome exceeds operatingincome'}