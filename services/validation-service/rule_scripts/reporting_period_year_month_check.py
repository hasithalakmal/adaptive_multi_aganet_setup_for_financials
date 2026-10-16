def process(*args):
    reporting_period=args[0]
    import re
    match=re.fullmatch(r"(\d{4})-(\d{2})",reporting_period)
    if not match:
        return {"valid":False,"description":"does not match YYYY-MM"}
    year,month=match.groups()
    if not 1<=int(month)<=12:
        return {"valid":False,"description":"month out of range 01-12"}
    return {"valid":True,"description":"valid"}
