def process(*args):
    reporting_currency=args[0]
    if isinstance(reporting_currency,str) and len(reporting_currency)==3 and reporting_currency.isalpha():
        return {"valid":True,"description":""}
    else:
        return {"valid":False,"description":"Reporting currency must be 3 alphabetic characters"}