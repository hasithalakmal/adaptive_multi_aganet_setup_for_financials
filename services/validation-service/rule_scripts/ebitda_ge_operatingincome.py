def process(ebitda, operatingincome):
    try:
        e=float(ebitda); o=float(operatingincome)
    except Exception:
        return {"valid":False, "description":"Non-numeric values"}
    if e>=o:
        return {"valid":True, "description":"EBITDA >= Operating Income"}
    return {"valid":False, "description":"EBITDA < Operating Income"}