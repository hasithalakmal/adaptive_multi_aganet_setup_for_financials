def process(*args):
    ebitda, operatingincome = args[:2]
    try:
        valid = float(ebitda) >= float(operatingincome)
    except Exception:
        return {"valid":False,"description":"Invalid numeric inputs"}
    return {"valid":valid,"description":("EBITDA " + ("meets" if valid else "does not meet") + " the operating income requirement")}