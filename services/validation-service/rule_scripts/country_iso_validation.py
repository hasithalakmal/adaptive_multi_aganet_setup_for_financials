def process(*args):
    code=args[0]
    valid=bool(code and isinstance(code,str) and len(code)==3 and code.isalpha() and code.upper() in {'USA','CAN','MEX','GBR','FRA','DEU','JPN','CHN','AUS','BRA'})
    return {'valid':valid,'description':f'ISO 3166-1 alpha-3 code: {code}' if valid else 'Invalid country ISO code'}