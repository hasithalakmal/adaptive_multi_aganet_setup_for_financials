import datetime
def process(*args):
    year=args[0]
    try:
        y=int(year)
    except Exception:
        return {"valid":False,"description":"Invalid year"}
    current=datetime.datetime.now().year
    if y>current:
        return {"valid":False,"description":"Year is in future"}
    return {"valid":True,"description":"Year is valid"}