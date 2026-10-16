def process(*args):
    fiscal_year=args[0]
    if isinstance(fiscal_year,int) and 1900<=fiscal_year<=2100 and len(str(fiscal_year))==4:
        return {"valid":True,"description":"Fiscal year is valid."}
    return {"valid":False,"description":"Fiscal year must be a 4-digit integer between 1900 and 2100."}