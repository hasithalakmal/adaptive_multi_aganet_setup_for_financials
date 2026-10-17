import re

def process(*args):
    exchange=args[0]
    if isinstance(exchange,str) and re.fullmatch(r'[A-Z]{2,4}',exchange):
        return {'valid':True,'description':'OK'}
    return {'valid':False,'description':'Exchange code must be 2-4 uppercase letters'}