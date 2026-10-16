def process(roe, roa):
    try:
        r1=float(roe)
        r2=float(roa)
    except Exception:
        return {"valid":False,"description":"invalid numeric input"}
    ok= -100<=r1<=100 and -100<=r2<=100
    return {"valid":ok,"description":"" if ok else f"{roe if not -100<=r1<=100 else ''}{' ' if not ok else ''}{roa if not -100<=r2<=100 else ''} out of range"}