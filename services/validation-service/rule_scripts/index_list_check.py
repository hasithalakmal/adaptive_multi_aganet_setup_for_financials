import re

def process(*args):
    index=args[0] if args else ''
    known={'S&P 500','NASDAQ','DJIA','FTSE 100','DAX','Nikkei 225'}
    valid=bool(re.fullmatch(r"[A-Za-z0-9 &]+",index)) and index in known
    return {'valid':valid,'description':'' if valid else f"{index!r} not a recognized market index"}