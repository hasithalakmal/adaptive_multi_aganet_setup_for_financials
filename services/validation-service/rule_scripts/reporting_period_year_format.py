def process(*args):
    reporting_period=args[0]
    import re
    try:
        if re.fullmatch(r'\d{4}',reporting_period):
            year=int(reporting_period)
        elif re.fullmatch(r'\d{4}-\d{2}-\d{2}',reporting_period):
            year=int(reporting_period[:4])
        else:
            return{"valid":False,"description":"Format must be YYYY or YYYY-MM-DD"}
        if 1900<=year<=2100:
            return{"valid":True,"description":"Valid reporting period"}
        else:
            return{"valid":False,"description":"Year out of range"}
    except Exception:
        return{"valid":False,"description":"Invalid input"}
