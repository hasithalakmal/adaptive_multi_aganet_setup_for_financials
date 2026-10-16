def process(*args):
    try:
        opinc, ebitda = args
        opinc=float(opinc); ebitda=float(ebitda)
        valid=ebitda<=opinc
    except Exception as e:
        return{"valid":False,"description":"Invalid numeric input"}
    return{"valid":valid,"description":f"EBITDA {'exceeds' if not valid else 'does not exceed'} operating income"}
