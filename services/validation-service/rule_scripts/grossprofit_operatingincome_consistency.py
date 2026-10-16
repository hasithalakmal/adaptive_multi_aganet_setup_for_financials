def process(grossprofit, operatingincome):
    try:
        gp=float(grossprofit)
        oi=float(operatingincome)
        valid=oi<=gp
    except Exception:
        valid=False
    return {'valid':valid,'description':'operatingincome must not exceed grossprofit'}