import datetime
def process(*args):
    try:
        dy = args[0]
        if isinstance(dy, str):
            dy = datetime.datetime.fromisoformat(dy).date()
        if not isinstance(dy, (datetime.date, datetime.datetime)):
            return {"valid":False,"description":"Invalid or missing fiscal_year_end"}
        if isinstance(dy,datetime.datetime):
            dy=dy.date()
        return {"valid":dy<=datetime.date.today(),"description":"Fiscal year end must not be in the future"}
    except Exception as e:
        return {"valid":False,"description"f"Parse error:{e}")