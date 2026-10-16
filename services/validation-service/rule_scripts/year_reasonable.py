import datetime
def process(*args):
    if len(args)!=1:
        return {"valid":False,"description":"Expected one argument"}
    try:
        year=int(args[0])
    except Exception:
        return {"valid":False,"description":"Year must be an integer"}
    current_year=datetime.datetime.now().year
    if 1900<=year<=current_year:
        return {"valid":True,"description":"Year is within the reasonable range"}
    else:
        return {"valid":False,"description":"Year must be between 1900 and %d"%current_year}
