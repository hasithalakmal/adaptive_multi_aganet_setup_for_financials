def process(*args):
    reporting_year=args[0]
    try:
        y=int(reporting_year)
    except Exception:
        return {"valid":False,"description":"not an integer"}
    if 1900<=y<=2026:
        return {"valid":True,"description":"valid year"}
    else:
        return {"valid":False,"description":"out of range"}