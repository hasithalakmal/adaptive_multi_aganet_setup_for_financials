import datetime

def process(*args):
    fiscalyearend=args[0] if args else None
    try:
        if isinstance(fiscalyearend,str):
            dt=datetime.datetime.strptime(fiscalyearend,'%Y-%m-%d').date()
        elif isinstance(fiscalyearend,datetime.date):
            dt=fiscalyearend
        else:
            return {"valid":False,"description":"Invalid type"}
        today=datetime.date.today()
        if dt<=today:
            return {"valid":True,"description":"Date is not in the future"}
        return {"valid":False,"description":"Date is in the future"}
    except Exception as e:
        return {"valid":False,"description":str(e)}