def process(*args):
    sectors={'Energy','Materials','Industrials','Consumer Discretionary','Consumer Staples','Health Care','Financials','Information Technology','Communication Services','Utilities','Real Estate','Public Utilities'}
    g=args[0] if args else None
    valid=g in sectors
    return {'valid':valid,'description':('Valid GICS sector' if valid else 'Invalid GICS sector')}
