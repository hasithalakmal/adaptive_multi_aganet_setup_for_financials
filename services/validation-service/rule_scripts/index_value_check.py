def process(*args):
    index=args[0] if args else None
    valid=index in {'S&P500','NASDAQ','DOWJ','FTSE','NIKKEI','HSI'}
    desc='Valid index' if valid else f'Unrecognized index: {index}'
    return {'valid':valid,'description':desc}