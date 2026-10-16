def process(*args):
    index = args[0] if args else None
    known = {'S&P 500','NASDAQ','DOWJ','FTSE 100','NIKKEI 225','DAX','CAC 40','HSI','ASX 200','SSE Composite'}
    if isinstance(index,str) and index.upper() in {k.upper() for k in known}:
        return {'valid':True,'description':'Index recognized'}
    return {'valid':False,'description':'Index not in known list'}