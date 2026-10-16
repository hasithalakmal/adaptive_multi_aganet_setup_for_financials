import re

def process(*args):
    index=args[0]
    supported={'SPX','NASDAQ','DOW','RUSSELL','FTSE','DAX'}
    valid=bool(index) and index in supported
    description='Index OK' if valid else f'Invalid index: {index}'
    return {'valid':valid,'description':description}
