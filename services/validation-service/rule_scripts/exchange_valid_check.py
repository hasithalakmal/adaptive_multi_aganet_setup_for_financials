def process(*args):
    exchange = args[0] if args else None
    valid_exchanges = {'NYSE','NASDAQ','AMEX','TSX','LSE','HKEX','SSE','BSE'}
    if isinstance(exchange,str) and exchange.upper() in valid_exchanges:
        return {'valid':True,'description':'Exchange recognized'}
    return {'valid':False,'description':'Unrecognized exchange code'}