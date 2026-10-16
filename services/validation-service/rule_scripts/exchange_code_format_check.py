def process(*args):
    exchange=args[0] if args else None
    valid=bool(exchange and isinstance(exchange,str) and exchange.upper() in {'NYSE','NASDAQ','LSE','TSX','AMEX','BSE','HKEX','SSE','JPX','ASX'})
    return {'valid':valid,'description':('Valid exchange' if valid else 'Invalid exchange')}