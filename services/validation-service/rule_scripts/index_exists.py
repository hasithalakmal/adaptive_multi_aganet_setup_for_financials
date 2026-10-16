def process(*args):
    index=args[0] if args else None
    known={'S&P 500','NASDAQ','FTSE 100','DAX','NIKKEI 225'}
    if isinstance(index,str) and index in known:
        return {'valid':True,'description':'Index recognized'}
    return {'valid':False,'description':'Invalid or unknown index'}