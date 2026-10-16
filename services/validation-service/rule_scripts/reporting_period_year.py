def process(*args):
    reporting_period=args[0]
    try:
        yr=int(reporting_period)
        if 1000<=yr<=9999:
            return{"valid":True,"description":""}
    except Exception:
        pass
    return{"valid":False,"description":"reporting_period must be a four-digit year"}
