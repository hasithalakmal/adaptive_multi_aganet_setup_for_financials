import datetime
def process(*args):
    if len(args)!=1:return{"valid":False,"description":"Missing year"}
    year=args[0]
    try: y=int(year)
    except Exception: return{"valid":False,"description":"Year not integer"}
    current=datetime.datetime.now().year
    if 1900<=y<=current:return{"valid":True,"description":"Year in range"}
    return{"valid":False,"description":"Year out of range"}