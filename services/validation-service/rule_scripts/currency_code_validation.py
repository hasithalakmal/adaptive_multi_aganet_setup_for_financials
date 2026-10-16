def process(*args):
    if len(args)!=1:
        return {"valid":False,"description":"Expected 1 argument"}
    cur=args[0]
    if not isinstance(cur,str):
        return {"valid":False,"description":"Currency must be a string"}
    cur=cur.strip().upper()
    if len(cur)!=3 or not cur.isalpha():
        return {"valid":False,"description":"Must be three letters"}
    common={'USD','EUR','GBP','JPY','CHF','CAD','AUD','CNY','NZD','SEK'}
    if cur not in common:
        return {"valid":False,"description":"Unrecognized currency code"}
    return {"valid":True,"description":"Valid ISO 4217 code"}