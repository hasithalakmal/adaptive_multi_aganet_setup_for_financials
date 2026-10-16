def process(*args):
    fy, ry = args
    # extract year from fiscalyearend (int or date string)
    try:
        fy_year = int(str(fy)[:4])
    except Exception:
        return {"valid":False,"description":"Invalid fiscalyearend format"}
    try:
        ry_year = int(str(ry)[:4])
    except Exception:
        return {"valid":False,"description":"Invalid reportyear format"}
    if fy_year == ry_year:
        return {"valid":True,"description":"Fiscal year end matches report year"}
    else:
        return {"valid":False,"description":f"Fiscal year end year {fy_year} not in report year {ry_year}"}