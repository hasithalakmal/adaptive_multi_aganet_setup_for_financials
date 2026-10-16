def process(*args):
    index = args[0] if args else None
    known = {'S&P 500','NASDAQ','DOWJ','FTSE 100','NIKKEI 225','DAX','CAC 40','Hang Seng','ASX 200','BSE Sensex'}
    valid = isinstance(index,str) and index.strip().upper() in {k.upper() for k in known}
    desc = 'Valid index' if valid else f'Invalid index: {index}'
    return {'valid': valid, 'description': desc}