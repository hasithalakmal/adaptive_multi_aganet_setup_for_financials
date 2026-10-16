def process(*args):
    exchange=args[0]
    exchanges={'NYSE','NASDAQ','LSE','TSX','JPX','HKEX','SSE','BSE','Euronext','ASX'}
    if exchange in exchanges:
        return {'valid':True,'description':'Exchange recognized'}
    else:
        return {'valid':False,'description':'Exchange not recognized'}}