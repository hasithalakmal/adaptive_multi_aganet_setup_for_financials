def process(*args):
    reportyear,fiscalyearend=args
    try:
        fy_year=int(fiscalyearend.split('-')[0])
    except Exception:
        return{"valid":False,"description":"fiscalyearend not in YYYY-MM-DD"}
    try:
        r_year=int(reportyear)
    except Exception:
        return{"valid":False,"description":"reportyear not integer"}
    if fy_year==r_year:
        return{"valid":True,"description":"match"}
    return{"valid":False,"description":"mismatch"}