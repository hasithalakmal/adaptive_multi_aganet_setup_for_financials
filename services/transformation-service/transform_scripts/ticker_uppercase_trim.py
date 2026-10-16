import re

def process(*args):
    ticker=args[0]
    if isinstance(ticker,str):
        ticker=ticker.strip().upper()
    else:
        ticker=''
    return {'outputs':{'ticker':ticker}}
