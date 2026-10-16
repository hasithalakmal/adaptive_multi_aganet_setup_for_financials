import datetime

def process(*args):
    reportyear=args[0]
    try:
        year=int(reportyear)
    except Exception:
        return{"valid":False,"description":"reportyear not an integer"}
    current_year=datetime.datetime.now().year
    if year>current_year:
        return{"valid":False,"description":"reportyear is in the future"}
    return{"valid":True,"description":"reportyear is valid"}